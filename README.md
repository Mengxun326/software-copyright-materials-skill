# 软著申请材料 Skill · PDF 提交增强版

从真实软件项目整理软著申请资料，先形成可核对的草稿和可编辑原稿，再交付 PDF 正式提交版。兼容支持本地 `SKILL.md` 的代码助手。

本仓库基于 [Fokkyp/SoftwareCopyright-Skill](https://github.com/Fokkyp/SoftwareCopyright-Skill) 改进，保留上游署名，采用 **AGPL-3.0** 许可证。[原始项目与改进说明](NOTICE.md)

## 这版改进了什么

- **正式提交材料为 PDF**，Word、Markdown 和申请表 TXT 作为可编辑原稿或填报辅助保留。
- **代码鉴别材料只交付一个 PDF，共60页：前30页＋后30页。** 按先前段、后后段排列，页码连续1至60，不加入封面、目录或分隔空白页。
- 整个程序不足60页时，提交全部实际页数，不补写、重复或插入空白页凑数。
- 增加 PDF 合并脚本：检查两段是否各30页、合并页数和顺序，以及合并前后逐页提取文字是否一致；预先拒绝覆盖输入文件。
- 多位著作权人或明确合作开发时，同步准备合作开发协议，并提供**已脱敏的 Word 模板和 Markdown 骨架**，按实际人数调整。
- 模板不保留任何真实姓名、证件号码、签名图片或项目数据，签署日期与开发完成日期分别处理。
- 保留上游的业务分析、真实源码选材、字段与草稿确认、操作手册、自动截图、内容指纹及 OfficeCLI 原稿校验流程。

这些是本仓库的材料交付流程与质量要求，实际登记字段、资料清单和网站限制以申请时的官方要求及用户确认的信息为准。脚本不会替用户完成官网登记或作出权属认定。

## 安装

```bash
git clone https://github.com/Mengxun326/software-copyright-materials-skill.git
```

将仓库中的 **`software-copyright-materials/` 子目录**复制到你的代码助手要求的用户或项目级技能目录。不要把仓库根目录当作单个技能安装。按所用工具的要求刷新技能列表或重新打开会话。

安装后的主入口是 [SKILL.md](software-copyright-materials/SKILL.md)。

## 使用

在代码助手中打开真实项目，然后说明：

> 使用软著申请资料技能，为当前项目生成申请材料。正式提交版使用 PDF；代码鉴别材料为一个60页 PDF，包含前30页和后30页。著作权人超过一位时，同时准备合作开发协议。

根据引导确认软件名称、版本、实际业务、著作权人、开发环境、源码选取和草稿。没有确认的证件信息、合作期限、个人分工和权利比例不会自动编造；签字或盖章由合作人实际完成。

## 输出结构

```text
软件著作权申请资料/
├── 草稿/                         # 业务说明、申请字段、源码与手册、协议草稿
├── 截图/                         # 真实截图和清单
└── 正式资料/
    ├── ...docx                   # 可编辑原稿
    ├── 申请表信息.txt             # 官网填报辅助，不是官网出具的申请表
    └── PDF提交版/
        ├── 软件全称_代码鉴别材料.pdf  # 单个文件，前后各30页，共60页
        ├── 软件全称_操作手册.pdf
        ├── 软件全称_合作开发协议.pdf  # 适用时生成
        └── PDF生成清单.json        # 本地核对记录，不放入提交包
```

正式提交压缩包只包含本次需要的 PDF，不把两段代码中间文件和 Word/TXT 原稿混入提交包。源码不足60页时，代码 PDF 为完整程序的全部实际页数。

## 环境与依赖

| 用途 | 要求 |
| --- | --- |
| 项目分析与资料整理 | Python 3.10+ |
| Word 原稿生成与检查 | 全局可用的 [OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) |
| PDF 导出 | 可用的 Word/WPS、OfficeCLI PDF 导出器，或 LibreOffice |
| PDF 合并与页数检查 | `pypdf` |
| 自动截图（可选） | Node.js 18+、`@playwright/cli@0.1.20` 和 Chrome |
| PDF 目视复核（可选工具） | Poppler 或 PyMuPDF |

```bash
python -m pip install -r requirements.txt
```

OfficeCLI 并非每种环境都具备 PDF 导出器。遇到“无导出插件”必须另用确实可用的导出方式，不能把 Word 生成成功视为 PDF 已完成。导出引擎改变时要重新核对分页和每页行数，必要时在导出副本上校准行距，保持源码文本不变。

## 单独合并已导出的代码 PDF

下面命令假定 `front.pdf` 与 `back.pdf` 已分别核验为30页；它负责合并，不负责 DOCX 到 PDF 的转换：

```bash
python software-copyright-materials/scripts/finalize_submission_pdfs.py --software-name "示例软件" --out-dir "output/PDF提交版" --front "front.pdf" --back "back.pdf" --manual "manual.pdf" --agreement "agreement.pdf"
```

非合作开发时省略 `--agreement`。不足60页的完整程序使用 `--all-code "all-code.pdf"` 替代 `--front/--back`。

脚本会拒绝页数不符、缺失或加密的文件。文字对照不能证明字体、图片和分页外观正确，最终 PDF 仍需渲染检查，重点核对第1、30、31、60页及协议签字区域。

## 开发验证

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s software-copyright-materials/tests -v
```

测试覆盖源码发现、代码行处理、手册生成、确认内容指纹、截图、OfficeCLI 命令组织、PDF 合并顺序及异常输入、协议模板脱敏。测试使用合成资料与临时目录，不包含真实申请人的数据。

## 版本与来源

**2.8.0（2026-12-05）**：新增并整理 PDF 正式提交规则、单文件60页代码材料、合作开发协议及脱敏模板、PDF 合并工具与相应测试。上游安装版本为2.7。仓库只发布通用技能和测试，不包含开发项目、已填写协议、签名、身份证明或真实提交材料。
