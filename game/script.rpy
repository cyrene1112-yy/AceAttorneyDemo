# 角色定义
define 成步堂 = Character("成步堂", color="#0000ff")
define 嫌疑人 = Character("嫌疑人", color="#ff0000")

# 证物列表，存放玩家收集到的证物字典
default inventory = []

# 游戏入口
label start:
    成步堂 "游戏开始了"

    # 设置搜查场景背景
    scene bg_scene

    # 呼出搜查界面，等待玩家点击
    call screen investigation

# 发现匕首的分支
label find_knife:
    # 隐藏搜查界面
    hide screen investigation
    成步堂 "发现了一把带血的匕首！"

    # 将匕首加入证物列表
    $ inventory.append({"name": "带血的匕首", "image": "item_knife.png", "desc": "凶器"})

    jump trial_scene

# 法庭审判环节
label trial_scene:
    # 切换法庭背景，显示证人立绘
    scene bg_court
    show char_witness

    嫌疑人 "我当时什么武器都没看到！绝对没有！"

    # 询问选项菜单
    menu:
        "继续询问":
            成步堂 "你确定吗？再仔细想想！"
            jump trial_scene

        "出示证物":
            # 打开背包界面，等待玩家选择证物
            call screen court_record

            # 判断玩家选中的证物
            if _return == "带血的匕首":
                成步堂 "异议！这把匕首你怎么解释！"
                嫌疑人 "不……不是我……！"
                jump demo_end
            else:
                成步堂 "等等，我好像搞错了..."
                jump trial_scene

# Demo 结束
label demo_end:
    "Demo 结束，感谢游玩！"
    return
