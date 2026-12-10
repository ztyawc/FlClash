# FlClash 特供版：Concord 定制协议

客户端基于 FlClash v0.9.6-pre.2，保留 Android 包名 `com.follow.clash.dev`
及固定签名配置，构建 Android arm64 APK 和 Windows x64 安装版 EXE。

| 协议 | YAML 入口 | 范围 |
| --- | --- | --- |
| QyProxy / CN2 | `type: qyproxy` | primary、cn2、cn2_download；IPv4 TCP/UDP、CHAP-MD5、心跳和隧道 DNS |
| CMCC 教育加速 | `type: socks5` + `cmcc-auth-method` | 0x80/0x82 私有认证、TCP/UDP 上行混淆 |
| UU 下载 SNI | `type: uusni` | custom-SNI、IPv4 节点、TCP、无外层 TLS，支持 uusni 分享链接 |
| VK S6 下载 | `type: vk-s6` | IPv4 TCP、会话凭据、端口范围；不支持游戏 UDP |

这些协议由 Concord 进程内的 Rust 模块实现，不需要 mihomo 子进程或本地 SOCKS 中转。
现有专用协议 YAML 字段保持兼容。节点参数、账号登录和续期由用户自行提供。
编译和模拟节点测试不等同于当前真实节点或手机上的连通性验证。

## 从源码构建

Concord 固定到 `patches/concord-cn2.json` 中的上游提交，定制部分保存在
`patches/concord-cn2.patch`。应用脚本同时检查上游提交和补丁 SHA-256，防止升级时
把补丁应用到不兼容版本；重复执行不会再次修改源码。

```sh
git submodule update --init --recursive
python3 tool/apply_concord_cn2.py
flutter pub get
dart tool/package.dart android --env stable --arch arm64
# Windows 主机：
dart tool/package.dart windows --env stable --arch amd64 --targets exe
```

使用上游要求的 Flutter、Rust、Go 和平台编译工具链。Android 特供版通过
`FLCLASH_SPECIAL_EDITION=true` 启用固定签名，配置见 [SIGNING.md](SIGNING.md)。
构建流水线验证 APK 包名、唯一 ABI、原生 Concord 库和固定签名证书；Windows
流水线验证客户端、Concord、Helper 和安装器产物。

协议行为参考同一仓库的 `core-cn2` 分支，原始协议适配以 GPL-3.0 发布。
Concord 的原有许可证和第三方声明保留在子模块内。
