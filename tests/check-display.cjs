const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");

const src = fs.readFileSync(path.join(__dirname, "..", "display-ru.js"), "utf8");
const ctx = { Gu: "ru", __CB_RU_FINDINGS__: {} };
vm.runInNewContext(src, ctx);
const title = "1 call crossed the long-context price line, $1.50 extra";
const fix = {
  destination: "manual",
  text: "Compact or start a fresh session before the prompt passes 272.0K on GPT-6.2 Sol."
};
const sample = "1 of 10 calls (10.0%) in 1 session sent more prompt tokens than the model's long-context threshold (GPT-6.2 Sol above 272.0K: 1 call), so each of those requests billed at the higher tier. The context may have been needed; this is what it cost.";
assert.match(ctx.cbRuFindingTitle(title), /доплата \$1\.50/);
assert.match(ctx.cbRuFindingTitle("2 possibly low-worth expensive sessions"), /проверить \(2\)/);
assert.match(ctx.cbRuExplanation(sample), /GPT-6.2 Sol свыше 272.0K — вызовов: 1/);
assert.match(ctx.cbRuFixText(fix), /272.0K токенов для GPT-6.2 Sol/);
assert.equal(ctx.cbRuFixText({...fix, destination:"shell-config"}), fix.text);
assert.equal(ctx.cbRuDuration("2h 17m"), "2\u00a0ч 17\u00a0мин");
assert.equal(ctx.cbRuExplanation("custom/unknown"), "custom/unknown");
ctx.Gu = "en";
assert.equal(ctx.cbRuFindingTitle(title), title);
assert.equal(ctx.cbRuFixText(fix), fix.text);
assert.equal(ctx.cbRuExplanation(sample), sample);
assert.equal(ctx.cbRuDuration("23s"), "23s");
