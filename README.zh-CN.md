[English](README.md)

# Apple Music Downloader · 桌面下载流程更新

本次源码发布基于 [Mrgu2/gu_music_downloader 1.1.5](https://github.com/Mrgu2/gu_music_downloader)，包含此前提交给上游的桌面功能改动，见 [PR #5](https://github.com/Mrgu2/gu_music_downloader/pull/5)。

## 桌面版更新 v1.1.5-desktop-workflow.2 · Wrapper 断连恢复

启动容器后等待 3 秒，再检查两个端口。已运行的服务跳过等待。首个播放地址请求单独执行，结束后再并发请求。遇到连接提前关闭、连接错误或超时，分别等待 2、5、10 秒，最多重试三次。正常返回空行时不重试。

## 功能改动

| 功能 | 行为 |
| --- | --- |
| 文件整理 | 可保留文件夹结构，也可把歌曲平铺保存到输出目录，命名为 `[序号]歌名-专辑名-歌手`。歌单按原顺序编号，专辑按曲目号编号。歌单中的重复歌曲，以及失败重试的歌曲，保留原有位置。歌曲内嵌标签仍保留专辑信息。 |
| 封面命名 | 封面按 `cover-专辑名` 命名，保留原图片扩展名。同名封面会覆盖。 |
| 并发处理 | 歌曲信息准备、下载和可选转换可重叠进行。下载、转换并发数可分别设置为 1–32，默认均为 8。改动对后续新任务生效。 |
| 下载后自动转换 | 可保留原格式，或使用现有转换参数输出 FLAC、MP3。关闭「转换后保留原文件」时，只在转换成功后删除本任务新下载的原文件。转换失败和转换前已存在的原文件会保留。 |
| 任务进度和日志 | 分别显示准备、下载、转换进度。日志保留早期记录，页面停在底部时自动跟随新记录。独立转换队列也使用设置中的转换并发数。 |

## 从源码运行

安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)，从本 fork 的 [Releases](https://github.com/untimex/gu_music_downloader/releases) 下载并解压源码包，在解压目录运行：

```sh
uv sync --locked
uv run python -m gamdl.desktop_app
```

运行测试可使用 `uv run python -m unittest discover -s tests`。各平台的依赖和构建方法见[上游说明](https://github.com/Mrgu2/gu_music_downloader#readme)。

本次以源码形式发布下载流程、转换调度、文件整理和任务界面的改动，沿用上游 [MIT 许可证](LICENSE)。
