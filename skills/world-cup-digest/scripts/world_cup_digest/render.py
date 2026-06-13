from __future__ import annotations

import json
from typing import Any

from .models import DigestBundle, Match, ProviderResult, TeamStats, to_jsonable

# ==================== 中文标签 ====================

ZH = {
    "bundle_title": "# 世界杯赛事数据包",
    "generated": "生成时间",
    "season": "赛季",
    "date_filter": "日期筛选",
    "range_filter": "范围筛选",
    "live_filter": "实时筛选",
    "team_filter": "球队筛选",
    "match_filter": "对阵筛选",
    "providers": "数据源",
    "none": "无",
    "yes": "是",
    "warnings": "数据质量警告",
    "normalized": "已标准化比赛",
    "no_matches": "未找到标准化比赛数据。请通过网络搜索官方FIFA页面和赛事报道后进行综合分析。",
    "provider_results": "数据源结果",
    "ok": "状态",
    "cached": "已缓存",
    "source_only": "仅来源",
    "error": "错误",
    "next_steps": "下一步验证",
    "step1": "通过FIFA核实官方比分/赛程身份。",
    "step2": "搜索至少一篇权威赛事报道。",
    "step3": "如数据源未包含阵容/球员评分，通过搜索补充。",
    "step4": "不要综合未核实的统计数据。",
    "match_id": "比赛ID",
    "kickoff": "开球时间",
    "status": "状态",
    "stage": "阶段",
    "venue": "场馆",
    "source": "来源",
    "events": "事件",
    "stats": "数据",
    "tbd": "待定",
    # 渲染标签
    "goals": "进球",
    "yellow": "黄牌",
    "red": "红牌",
    "sub": "换人",
    "var": "VAR",
}

EN = {
    "bundle_title": "# World Cup research bundle",
    "generated": "Generated",
    "season": "Season",
    "date_filter": "Date filter",
    "range_filter": "Range filter",
    "live_filter": "Live filter",
    "team_filter": "Team filter",
    "match_filter": "Match filter",
    "providers": "Providers",
    "none": "none",
    "yes": "yes",
    "warnings": "Data quality warnings",
    "normalized": "Normalized matches",
    "no_matches": "No normalized matches found. Browse official FIFA pages and match reports before synthesis.",
    "provider_results": "Provider results",
    "ok": "OK",
    "cached": "Cached",
    "source_only": "Source only",
    "error": "Error",
    "next_steps": "Next verification steps",
    "step1": "Verify official score/fixture identity with FIFA.",
    "step2": "Search for at least one reputable match report.",
    "step3": "Search for lineups/player ratings if the provider payload does not include them.",
    "step4": "Do not synthesize unverified stats.",
    "match_id": "Match id",
    "kickoff": "Kickoff",
    "status": "Status",
    "stage": "Stage",
    "venue": "Venue",
    "source": "Source",
    "events": "Events",
    "stats": "Stats",
    "tbd": "TBD",
    "goals": "Goal",
    "yellow": "Yellow",
    "red": "Red",
    "sub": "Substitution",
    "var": "VAR",
}


def _t(lang: str, key: str) -> str:
    """Get translated string."""
    table = ZH if lang == "zh" else EN
    return table.get(key, key)


def render_json(bundle: DigestBundle) -> str:
    return json.dumps(to_jsonable(bundle), ensure_ascii=False, indent=2) + "\n"


def render_compact(bundle: DigestBundle) -> str:
    lang = bundle.query.lang or "zh"
    lines = [f"world-cup-digest · {bundle.generated_at}", ""]
    for warning in bundle.warnings:
        lines.append(f"⚠ {warning}")
    matches = bundle.matches()
    if not matches:
        lines.append(_t(lang, "no_matches"))
    for match in matches:
        score = match.score_text.replace(" x ", " - ") if lang == "zh" else match.score_text
        lines.append(f"- {match.label}: {score} · {match.status or 'unknown'} · {match.stage or ''}")
    return "\n".join(lines).rstrip() + "\n"


def render_markdown(bundle: DigestBundle) -> str:
    lang = bundle.query.lang or "zh"
    lines = [
        _t(lang, "bundle_title"),
        "",
        f"- {_t(lang, 'generated')}: {bundle.generated_at}",
        f"- {_t(lang, 'season')}: {bundle.query.season}",
        f"- {_t(lang, 'date_filter')}: {bundle.query.date or _t(lang, 'none')}",
        f"- {_t(lang, 'range_filter')}: {format_range(bundle.query.start_date, bundle.query.end_date, lang)}",
        f"- {_t(lang, 'live_filter')}: {_t(lang, 'yes') if bundle.query.live else 'no'}",
        f"- {_t(lang, 'team_filter')}: {bundle.query.team or _t(lang, 'none')}",
        f"- {_t(lang, 'match_filter')}: {bundle.query.match or bundle.query.match_id or _t(lang, 'none')}",
        f"- {_t(lang, 'providers')}: {', '.join(bundle.query.providers) or _t(lang, 'none')}",
        "",
    ]
    if bundle.warnings:
        lines.extend([f"## {_t(lang, 'warnings')}", ""])
        lines.extend(f"- {warning}" for warning in bundle.warnings)
        lines.append("")

    lines.extend([f"## {_t(lang, 'normalized')}", ""])
    matches = bundle.matches()
    if not matches:
        lines.append(_t(lang, "no_matches"))
    else:
        for match in matches:
            lines.extend(render_match(match, lang))

    lines.extend(["", f"## {_t(lang, 'provider_results')}"])
    for result in bundle.results:
        lines.extend(render_provider_result(result, lang))

    lines.extend([
        "",
        f"## {_t(lang, 'next_steps')}",
        "",
        f"- {_t(lang, 'step1')}",
        f"- {_t(lang, 'step2')}",
        f"- {_t(lang, 'step3')}",
        f"- {_t(lang, 'step4')}",
    ])
    return "\n".join(lines).rstrip() + "\n"


def format_range(start: str, end: str, lang: str = "zh") -> str:
    if not start and not end:
        return _t(lang, "none")
    return f"{start or '?'} ~ {end or '?'}" if lang == "zh" else f"{start or '?'} to {end or '?'}"


def render_match(match: Match, lang: str = "zh") -> list[str]:
    score = match.score_text.replace(" x ", " - ") if lang == "zh" else match.score_text
    lines = [
        f"### {match.home.name} {score} {match.away.name}",
        "",
        f"- {_t(lang, 'match_id')}: `{match.id or 'unknown'}`",
        f"- {_t(lang, 'kickoff')}: {match.kickoff or 'unknown'}",
        f"- {_t(lang, 'status')}: {match.status or 'unknown'}",
        f"- {_t(lang, 'stage')}: {match.stage or 'unknown'}",
        f"- {_t(lang, 'venue')}: {match.venue or 'unknown'}",
        f"- {_t(lang, 'source')}: {match.source_provider or 'unknown'} {match.source_url or ''}".rstrip(),
    ]
    if match.events:
        lines.extend(["", f"{_t(lang, 'events')}："])
        for event in match.events:
            actor = f" - {event.player}" if event.player else ""
            detail = f" ({event.detail})" if event.detail else ""
            lines.append(f"- {event.minute}' {event.type} · {event.team}{actor}{detail}")
    if match.stats:
        lines.extend(["", f"{_t(lang, 'stats')}："])
        for side, stats in match.stats.items():
            stat_text = stats_to_text(stats)
            if stat_text:
                lines.append(f"- {side}: {stat_text}")
    return lines + [""]


def stats_to_text(stats: TeamStats) -> str:
    parts: list[str] = []
    if stats.possession is not None:
        parts.append(f"控球 {stats.possession}%")
    if stats.shots is not None:
        parts.append(f"射门 {stats.shots}")
    if stats.shots_on_target is not None:
        parts.append(f"射正 {stats.shots_on_target}")
    if stats.xg is not None:
        parts.append(f"xG {stats.xg}")
    if stats.corners is not None:
        parts.append(f"角球 {stats.corners}")
    return ", ".join(parts)


def render_provider_result(result: ProviderResult, lang: str = "zh") -> list[str]:
    lines = [
        "",
        f"### {result.provider}",
        "",
        f"- URL: `{result.url}`",
        f"- {_t(lang, 'ok')}: {result.ok}",
        f"- {_t(lang, 'cached')}: {result.cached}",
        f"- {_t(lang, 'source_only')}: {result.source_only}",
    ]
    if result.error:
        lines.append(f"- {_t(lang, 'error')}: `{result.error}`")
    elif result.data is not None:
        lines.extend(["", "```json", summarize_payload(result.data), "```"])
    return lines


def summarize_payload(payload: Any, max_chars: int = 1600) -> str:
    text = json.dumps(payload, ensure_ascii=False)
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "... [truncated]"
