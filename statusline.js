#!/usr/bin/env node
const chunks = [];
process.stdin.on('data', d => chunks.push(d));
process.stdin.on('end', () => {
  try {
    const data = JSON.parse(Buffer.concat(chunks).toString());
    const ctx = data.context_window;
    if (!ctx) { process.stdout.write(''); return; }

    const used = ctx.used_percentage != null ? ctx.used_percentage : 0;
    const size = ctx.context_window_size || 200000;
    const usedTokens = ctx.current_usage ? ctx.current_usage.input_tokens : 0;

    // Build bar: 20 chars wide
    const BAR_WIDTH = 20;
    const filled = Math.round((used / 100) * BAR_WIDTH);
    const bar = '█'.repeat(filled) + '░'.repeat(BAR_WIDTH - filled);

    // Color indicator
    let indicator;
    if (used < 50) indicator = '🟢';
    else if (used < 75) indicator = '🟡';
    else if (used < 90) indicator = '🟠';
    else indicator = '🔴';

    const pct = used.toFixed(1);
    const remaining = ctx.remaining_percentage != null ? ctx.remaining_percentage.toFixed(1) : (100 - used).toFixed(1);

    const outputTokens = ctx.current_usage ? ctx.current_usage.output_tokens : 0;
    const inputPct = size > 0 ? (usedTokens / size * 100).toFixed(1) : '0.0';
    const outputPct = size > 0 ? (outputTokens / size * 100).toFixed(1) : '0.0';

    // Model short name
    const modelName = data.model ? data.model.display_name || data.model.id : 'Claude';
    const shortModel = modelName.replace('Claude ', '').replace('claude-', '');

    process.stdout.write(`${indicator} [${bar}] ${pct}%用 ${remaining}%剩 │ ✦ ${shortModel} │ ↑${inputPct}% ↓${outputPct}%`);
  } catch {
    process.stdout.write('');
  }
});
