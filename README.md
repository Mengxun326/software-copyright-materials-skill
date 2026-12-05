# 软著申请材料 Skill

**从真实项目出发，整理申请信息、源码和操作手册，交付可核对的 PDF 材料。**

[![Skill checks](https://github.com/Mengxun326/software-copyright-materials-skill/actions/workflows/tests.yml/badge.svg)](https://github.com/Mengxun326/software-copyright-materials-skill/actions/workflows/tests.yml)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](#环境准备)

这是一个面向中文软件著作权申请材料整理的 Agent Skill，适用于支持本地 `SKILL.md` 的代码助手。它引导助手理解真实业务、选取源码、填写申请字段、撰写手册，并在用户确认后生成可编辑原稿及 PDF 正式提交版。

> **交付约定：正式提交使用 PDF。代码鉴别材料按前后各30页选材时，合并为一个文件，共60页，页码连续1至60。整个程序不足60页时提交全部实际页数。**

本仓库基于 [Fokkyp/SoftwareCopyright-Skill](https://github.com/Fokkyp/SoftwareCopyright-Skill) 改进，重点补充 PDF 提交流程、代码合并校验和合作开发协议模板。来源及修改记录见 [NOTICE.md](NOTICE.md)。

**导航：** [交付成果](#交付成果) · [快速开始](#快速开始) · [环境准备](#环境准备) · [工作流程](#工作流程) · [进阶用法](#进阶用法) · [常见问题](#常见问题)

## 交付成果

| 材料 | 用途与格式 |
| --- | --- |
| 代码鉴别材料 | 单个 PDF；通常由前30页和后30页组成，共60页；程序不足60页时为全部实际页数 |
| 操作手册 | PDF；按实际页面和流程撰写，可插入真实操作截图 |
| 合作开发协议 | 适用时生成 PDF；提供脱敏的 Word 模板与 Markdown 骨架，按实际合作人数调整 |
| 申请表信息 | TXT 填报辅助，集中整理软件名称、版本、开发环境和功能说明等字段 |
| 可编辑原稿 | 保留 Markdown 与 Word，方便核对和后续修改 |

正式提交包只放本次需要的 PDF。两段代码的中间文件、Word 原稿、申请表 TXT 和本地核对清单不混入提交包。

### 相比上游的主要改进

- **PDF 作为最终交付格式**：明确区分可编辑原稿、填报辅助和正式提交文件。
- **代码材料合并交付**：检查两段是否各30页，按前段、后段顺序合并为一个60页 PDF，并核对逐页提取文字是否一致。
- **合作开发协议纳入流程**：多位著作权人或明确合作开发时，同步准备协议，核对当事人与签字区。
- **通用协议模板**：移除真实姓名、证件号码、签名图片和项目资料，使用可替换占位符。
- **补充自动化检查**：覆盖 PDF 页数、合并顺序、异常输入、输入文件覆盖保护和模板脱敏。

## 快速开始

### 1. 获取技能

```bash
git clone https://github.com/Mengxun326/software-copyright-materials-skill.git
cd software-copyright-materials-skill
python -m pip install -r requirements.txt
```

将 **`software-copyright-materials/` 子目录**复制到所用代码助手的用户或项目级技能目录，再按该工具要求刷新技能列表或重新打开会话。技能入口为 [SKILL.md](software-copyright-materials/SKILL.md)。

Python 依赖安装完成后，还需要准备 Word 原稿生成和 PDF 导出工具，见[环境准备](#环境准备)。

### 2. 打开你的真实项目

向代码助手说明项目位置及材料要求，例如：

```text
使用软著申请资料技能，为当前项目生成软件著作权申请材料。
软件全称：填写你的软件名称。
版本号：填写实际版本。
正式提交材料使用 PDF。
代码鉴别材料按前后各30页合并为一个60页 PDF；不足60页则提交全部。
如为合作开发，请同时准备合作开发协议。
```

### 3. 核对草稿并生成材料

按引导确认软件用途、著作权人、日期、实际开发环境和源码选取，审阅申请字段、操作手册及适用的合作协议，再生成原稿和 PDF。最终检查页数、页码、截图、字体及签字区域。

## 环境准备

| 环节 | 所需工具 |
| --- | --- |
| 项目分析与草稿整理 | Python 3.10+ |
| Word 原稿生成与校验 | 全局可用的 [OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) |
| PDF 导出 | 可用的 Word/WPS、OfficeCLI PDF 导出器或 LibreOffice |
| PDF 合并与页数检查 | `pypdf`，由根目录 `requirements.txt` 安装 |
| 自动截图，可选 | Node.js 18+、`@playwright/cli@0.1.20`、Chrome |
| PDF 渲染复核 | Poppler、PyMuPDF 或其他可用的 PDF 查看工具 |

OfficeCLI 不保证在每个环境都有 PDF 导出器。若提示缺少导出插件，需改用可用的 PDF 导出工具；Word 生成成功不等于 PDF 已完成。切换导出引擎后，应重新核对分页与每页行数。

选择自动截图后，技能会检查指定版本的 Playwright CLI；需要安装或切换版本时先取得用户确认。也可自行提供截图，或明确暂时跳过并保留截图位置。

## 工作流程

1. **理解项目**：读取项目代码与文档，整理实际业务、目标用户和功能边界。
2. **确认申请信息**：核对软件名称、版本、著作权人、日期、环境和权利口径。
3. **准备材料草稿**：选取真实源码，撰写操作手册；合作开发时准备协议。
4. **采集操作截图**：使用真实运行页面截图，或整理用户提供的图片。
5. **审阅与生成原稿**：用户确认草稿后生成 Word/TXT，检查结构与内容一致性。
6. **导出 PDF**：合并代码材料，检查实际页数、页码、文字、截图及版式，再整理提交包。

代码材料仅从真实项目中提取，不通过补写、重复代码或空白页凑数。未确认的证件信息、合作期限、个人分工、权利比例和签署日期不会自动填写。

### 输出目录

```text
软件著作权申请资料/
├── 草稿/                              # 业务、申请字段、源码、手册及协议草稿
├── 截图/                              # 真实截图与图片清单
└── 正式资料/
    ├── 软件全称_操作手册.docx           # 可编辑原稿
    ├── 申请表信息.txt                   # 官网填报辅助
    └── PDF提交版/
        ├── 软件全称_代码鉴别材料.pdf     # 一个文件；前后各30页模式共60页
        ├── 软件全称_操作手册.pdf
        ├── 软件全称_合作开发协议.pdf     # 适用时生成
        └── PDF生成清单.json             # 本地核对记录，不放入提交包
```

## 进阶用法

### 合并已经导出的代码 PDF

合并脚本接收现成的 PDF，**不负责将 DOCX 转换为 PDF**。使用前，先确认 `front.pdf` 与 `back.pdf` 分别为30页。

在仓库根目录执行：

```bash
python software-copyright-materials/scripts/finalize_submission_pdfs.py --software-name "示例软件" --out-dir "output/PDF提交版" --front "front.pdf" --back "back.pdf" --manual "manual.pdf" --agreement "agreement.pdf"
```

- 非合作开发时，省略 `--agreement`。
- 整个程序不足60页时，使用 `--all-code "all-code.pdf"` 替代 `--front/--back`。
- 脚本拒绝缺失、加密、页数不符或会覆盖输入的文件。
- 合并完成后仍需查看最终 PDF，重点检查第1、30、31、60页及两段衔接处。

详细说明：[PDF 提交规则](software-copyright-materials/references/pdf_submission.md)。

### 使用合作开发协议模板

本仓库提供 [Word 模板](software-copyright-materials/assets/cooperative-development-agreement.docx) 和同源 [Markdown 骨架](software-copyright-materials/assets/cooperative-development-agreement.md)。先复制副本，再替换软件全称、版本、合作人、证件信息、合作期限和开发完成日期。

模板以四方版式为基础，使用时按实际人数增删。当事人与签字区应一一对应，实际签署日期与开发完成日期分别填写；签名和盖章由合作人完成。

详细说明：[合作开发协议规则](software-copyright-materials/references/cooperative_development_agreement.md)。

## 常见问题

**源码不足60页，也必须做成60页吗？**

不需要。提交完整程序的全部实际页数，不插入空白页，不重复或编造代码。

**为什么还有 Word 和 TXT？**

Word 用于编辑与核对，TXT 用于对照填写申请信息。它们是辅助原稿，最终提交版仍使用 PDF。

**运行合并脚本后，是否就完成全部申请材料？**

没有。脚本只处理已有 PDF 的合并和部分检查，项目分析、字段确认、手册、适用协议及 PDF 目视复核仍需完成。

**能自动提交软著申请吗？**

本技能负责材料整理，不代替官网登记、身份核验或权属确认。申请字段、资料清单及文件限制以申请时的官方要求和用户确认信息为准。

## 开发与验证

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s software-copyright-materials/tests -v
```

测试覆盖源码发现、代码排版、操作手册、确认内容指纹、截图、OfficeCLI 命令组织、PDF 合并与异常输入，以及协议模板脱敏。测试使用合成资料和临时目录；Windows 与 Linux 检查结果可在 [GitHub Actions](https://github.com/Mengxun326/software-copyright-materials-skill/actions/workflows/tests.yml) 查看。

## 来源与许可

当前版本：**2.8.0**。

原作者为 [Fokkyp](https://github.com/Fokkyp)，本仓库在上游2.7版技能基础上整理和改进 PDF 交付、代码合并及合作开发协议流程，由 [Mengxun326](https://github.com/Mengxun326) 维护。

本仓库采用 [GNU AGPL v3.0](LICENSE)，保留上游署名及许可证，来源与修改说明见 [NOTICE.md](NOTICE.md)。公开内容仅包含通用技能、脚本、测试和脱敏模板。
