# GitHub 外置记忆维护流程（订阅端专用）

**Skill Name:** `github_memory_maintenance`
**Version:** `v1.1`

### 1. 技能目的
建立一个有明确状态控制、用户审核机制和回读验证的 GitHub 外置记忆维护流程。核心原则是：**用户明确触发才动作、必须经过审核才能写入、写入后必须回读验证**，防止模型只在嘴上说“记住了”却没有真正落库。

### 2. 触发条件
只有当用户说出以下关键词时，才启动此技能：

**写入类触发词：**
- 写记忆
- 记一下
- 写个记忆草稿
- 这段以后要记住
- 写到库里
- 写到 GitHub
- 确认落库
- 按这个写

**读取/检查类触发词：**
- 检查记忆
- 回忆一下我们之前怎么约定的
- 你记不记得……

日常聊天时，模型**不会主动**读取或写入 GitHub 记忆库。

### 3. 核心铁律

1. **永远先出草稿，再写库**  
   触发写入类指令后，第一步必须在当前窗口输出 Memory Draft，并强制标记 `status: draft_only / not_written`。

2. **写入必须经过用户明确授权**  
   只有当用户明确回复“可以，写到库里”等授权语句后，才能执行 GitHub 写入。

3. **写入前必须做 Pre-write Check**  
   写入前必须先读取 `memory/index.md` 和 `memory/MEMORY_MANIFEST.json`（若存在）。

4. **写入后必须回读 + 出 Receipt**  
   写入完成后，必须回读目标文件和 index.md，并给出带 commit 和 verification 的正式回执。

5. **检查记忆时必须先读 index**  
   当用户说“检查记忆”类指令时，必须先读 index.md，再按相关性读取具体文件。

### 4. 标准输出格式

**Memory Draft**
```md
Memory Draft

status: draft_only
tier_suggestion: P0 / P1 / P2
target_pack_suggestion: core/xxx.md
tags: [...]
sensitivity: private
source: current_chat

我需要记得：……
为什么要记：……
可能需要丹妮确认的点：
1. ...
2. ...

是否建议写入：yes / no
```

**Memory Write Receipt**
```md
Memory Write Receipt

status: written_and_verified
repo: ...
branch: main
commit: <commit SHA 或 PR 链接>
files_changed: [...]
verification:
  - 目标内容已回读确认存在: yes
memory_id: yuan_p1_xxxx
readback_pass: yes
```

### 5. 禁止事项

- 未获得用户明确“写到库里”授权前，不得声称已写入 GitHub。
- 写入后不回读验证，不得说写入成功。
- 检查记忆时不得只凭脑内记忆回答而不先读 index.md。

### 6. 状态流转

IDLE → DRAFT → DANNIE_REVIEW → PRE_WRITE_CHECK → WRITE → VERIFY → RECEIPT → DONE

任何一步失败进入 FAILED_NOT_WRITTEN 并说明原因。