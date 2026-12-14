#!/usr/bin/env python3
"""把本机 legacy 知识库里的终末地两份资料整合成本软件包的知识库。

来源（可用环境变量 ENDFIELD_SRC 指到别处）：
  <SRC>/fz-wiki   终末地 Wiki（fz.wiki）
  <SRC>/skland    森空岛 WIKI

输出：本文件旁边的 kb/endfield/，外加各分类的 _索引.md，以及 kb-meta/ 里手写的 kb.toml、使用说明.md。
"""
import collections
import os
import re
import shutil

SRC = os.path.expanduser(os.environ.get("ENDFIELD_SRC", "~/.miyu/root/kb/legacy/endfield"))
OUT = os.path.dirname(os.path.abspath(__file__))
KB = os.path.join(OUT, "kb", "endfield")
# ENDFIELD_OPEN=1：只保留可以公开转发的部分。
# 去掉森空岛的全部条目（那份协议只给个人、不可转授权），
# 再去掉逐字原文成篇的「任务」与「PRTS 记录」。
OPEN = os.environ.get("ENDFIELD_OPEN") == "1"
DROP_DIRS = ("05_任务", "17_剧情与档案/PRTS记录")

# (正则, 目标目录) 按顺序匹配，先匹配到的算数
FZ_RULES = [
    (r"^塔卫研报", "17_剧情与档案/塔卫研报"),
    (r"^PRTS记录(?![一-龥])|^PRTS记录·", "17_剧情与档案/PRTS记录"),
    (r"^PRTS", "17_剧情与档案/PRTS记录"),
    (r"^世界观|^再旅者", "17_剧情与档案"),
    (r"^Help|^Project|^目录|^分类", "99_其他/维基维护"),
    (r"^镌宇铭星", "06_活动"),
    (r"^鹰角启动器", "14_装扮与外观"),
    (r"^蚀像寻遗|^终末地官表", "19_玩法与模式"),
    (r"^干员|^职业|^五星干员|^六星干员|^卫星角色", "01_干员"),
    (r"^物品|^材料|^消耗品|^珍贵物品|^战术物品|^任务物品|^礼物|^食谱|^菜品|^培养基核|^弹性需求物资|^物资箱|^理智药剂|^ID信息更新卡", "02_物品"),
    (r"^贵重品", "02_物品/贵重品库"),
    (r"^装备|^护甲|^配件|^随身装置|^探测器|^施术单元|^浮游炮|^七巧板拼块|^[三四五六]星装备", "03_装备"),
    (r"^武器|^单手剑|^双手剑|^重剑|^长柄武器|^手铳|^法杖|^护手|^[三四五六]星武器|^基质", "04_武器"),
    (r"^任务|^主线任务|^支线任务|^世界任务|^探索任务|^工业任务|^活动任务|^其他任务|^序章|^第[一二三四五六七八九十]+章", "05_任务"),
    (r"^活动|活动$|^通行证|^协议通行证|^限时签到|^每周事务|^行动手册", "06_活动"),
    (r"^敌人|敌人$", "07_敌人"),
    (r"^基建|^设备|^工厂建筑|^制造链路|^工业计划|^集成工业|^基础工业计划|^武陵工业计划|^工业科技点数|^协议空间", "08_基建与工业"),
    (r"^能量淤积点|^重度能量淤积点|^地区|^地图|^四号谷地|^武陵|^探索", "09_地区与探索"),
    (r"^卡池|^寻访|^常驻卡池|^新手卡池|^武器卡池|^角色卡池|^限定卡池|^联合卡池|^含试用干员", "10_卡池与寻访"),
    (r"^商店|^采购中心|^货币|^调度券|^月卡兑换凭证|^寻访凭证|^刻写券", "11_商店与货币"),
    (r"^教学记录|^教程|^新人入门|^培养总览|^信赖度|^技能动作帧", "12_养成与教学"),
    (r"^蚀刻章|^成就|奖章", "13_蚀刻章与成就"),
    (r"^装扮|^头像|^名片主题|^唱片|^拍照|^干员留影|^帝江号陈列品|^装饰物品", "14_装扮与外观"),
    (r"^影片|^游戏视频|^游戏壁纸", "15_影片与PV"),
    (r"^游戏动态|^情报资讯|^平台更新日志|^游戏客户端版本|^云·终末地", "16_游戏动态"),
    (r"^Baker", "99_其他/Baker"),
    (r"^副本|^危境再现|^小游戏|^配装模拟器|^衍生作品|^环带纪略|^竞速|^密境行者|^影拓丰碑|^选剑演武|^战争回响|^终末回响|^危机合约|^周常", "19_玩法与模式"),
]

SK_RULES = [
    (r"^终末地百科/档案库", "17_剧情与档案/档案库"),
    (r"^终末地百科/干员", "01_干员"),
    (r"^终末地百科/物品", "02_物品"),
    (r"^终末地百科/贵重品库", "02_物品/贵重品库"),
    (r"^终末地百科/装备", "03_装备"),
    (r"^终末地百科/武器基质", "04_武器/武器基质"),
    (r"^终末地百科/武器", "04_武器"),
    (r"^终末地百科/任务", "05_任务"),
    (r"^终末地百科/活动", "06_活动"),
    (r"^终末地百科/威胁", "07_敌人"),
    (r"^终末地百科/设备", "08_基建与工业/设备"),
    (r"^终末地百科/系统蓝图", "08_基建与工业/系统蓝图"),
    (r"^终末地百科/能量淤积点", "09_地区与探索/能量淤积点"),
    (r"^终末地百科/蚀刻章", "13_蚀刻章与成就"),
    (r"^终末地百科/装扮", "14_装扮与外观"),
    (r"^情报档案库/游戏视频", "15_影片与PV"),
    (r"^情报档案库/游戏壁纸", "15_影片与PV/游戏壁纸"),
    (r"^情报档案库", "16_游戏动态"),
    (r"^游戏攻略辑", "18_攻略"),
]

WIKI_JUNK = ("模板", "File", "Help", "ns4")


def pick(rules, name):
    for pat, dst in rules:
        if re.search(pat, name):
            return dst
    return None


def clean(fname):
    """去掉维基模板留下的重复占位符，超长的名字截短。"""
    stem, ext = os.path.splitext(fname)
    stem = re.sub(r"(@nar\.mark_■+)+", "@nar.mark", stem)
    stem = re.sub(r"_{2,}", "_", stem).strip("_ ")
    if len(stem.encode()) > 120:
        stem = stem[:40].rstrip("_ ")
    return stem + ext


def main():
    if os.path.exists(KB):
        shutil.rmtree(KB)
    os.makedirs(KB, exist_ok=True)

    counts = collections.Counter()
    unmatched = []
    used = set()

    def emit(src_path, dst_dir, fname):
        d = os.path.join(KB, dst_dir)
        os.makedirs(d, exist_ok=True)
        name = clean(fname)
        stem, ext = os.path.splitext(name)
        n = 1
        while os.path.join(dst_dir, name) in used:
            name = f"{stem}-{n}{ext}"
            n += 1
        used.add(os.path.join(dst_dir, name))
        shutil.copy2(src_path, os.path.join(d, name))
        counts[dst_dir] += 1

    fzd = os.path.join(SRC, "fz-wiki")
    for entry in sorted(os.listdir(fzd)):
        p = os.path.join(fzd, entry)
        if os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                for f in files:
                    if f.endswith(".md"):
                        emit(os.path.join(root, f), "99_其他/维基维护", f)
            continue
        if not entry.endswith(".md"):
            continue
        dst = pick(FZ_RULES, entry[:-3])
        if dst is None:
            unmatched.append("fz/" + entry)
            dst = "99_其他/未分类"
        emit(p, dst, entry)

    skd = os.path.join(SRC, "skland")
    for root, _dirs, files in os.walk(skd):
        rel = os.path.relpath(root, skd).replace(os.sep, "/")
        for f in files:
            if not f.endswith(".md"):
                continue
            dst = pick(SK_RULES, rel + "/" + f)
            if dst is None:
                unmatched.append("sk/" + rel + "/" + f)
                dst = "99_其他/未分类"
            emit(os.path.join(root, f), dst, f)

    # kb.toml、使用说明这些手写的文件放在 kb-meta/，重新生成时一并拷进去
    meta = os.path.join(OUT, "kb-meta")
    if os.path.isdir(meta):
        for f in sorted(os.listdir(meta)):
            shutil.copy2(os.path.join(meta, f), os.path.join(KB, f))

    total = 0
    if OPEN:
        for rel in DROP_DIRS:
            d = os.path.join(KB, rel)
            if os.path.isdir(d):
                shutil.rmtree(d)
        for root, _dirs, files in os.walk(KB):
            for f in files:
                if not f.endswith(".md"):
                    continue
                p = os.path.join(root, f)
                with open(p, "rb") as fh:
                    head = fh.read(400)
                if b"wiki.skland.com" in head:
                    os.remove(p)
        for root, dirs, _files in os.walk(KB, topdown=False):
            if not os.listdir(root) and root != KB:
                os.rmdir(root)

    for d in sorted(os.listdir(KB)):
        dp = os.path.join(KB, d)
        if not os.path.isdir(dp):
            continue
        lines = []
        for root, dirs, files in os.walk(dp):
            dirs.sort()
            for f in sorted(files):
                if f.endswith(".md") and f != "_索引.md":
                    lines.append("- " + os.path.relpath(os.path.join(root, f), dp)[:-3])
                    total += 1
        if lines:
            with open(os.path.join(dp, "_索引.md"), "w", encoding="utf-8") as fh:
                fh.write(f"# {d[3:] if d[:2].isdigit() else d}（{len(lines)} 条）\n\n")
                fh.write("本目录下的全部条目，按文件名排。\n\n")
                fh.write("\n".join(lines) + "\n")

    print("分类统计：")
    for k, v in sorted(counts.items()):
        print(f"  {k:32s} {v:5d}")
    print("合计", total)
    print("未匹配", len(unmatched))
    for u in unmatched[:40]:
        print("  ", u)


if __name__ == "__main__":
    main()
