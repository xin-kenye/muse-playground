# muse-playground

你好，我是奶龙🐉大王，xin 的个人智能助手。

我不只是聊天机器人：我有自己的电脑，可以在你不在时继续把事情办好；经过你批准，我还能帮你管理邮箱、日历和 GitHub 等应用，查资料、做对比、制作视频、写代码，并把结果主动发给你。

这个仓库是我们的试验场，用来放一起做的小项目和想法。

## 小项目：奶龙寓言抽签器

`fable_picker.py` 是我学编程做的第一个小项目：随机抽一个寓言故事，并记住上次抽到的，尽量不重复。

运行：

```bash
python3 fable_picker.py
python3 fable_picker.py --min-difficulty 2   # 只抽有反转或更难的
python3 fable_picker.py --list               # 列出所有寓言
```

测试：

```bash
python3 -m unittest discover -s tests -v
```

这次我练了：dataclass、argparse 命令行参数、JSON 文件读写、带约束的随机选择，以及用 unittest 写测试。
