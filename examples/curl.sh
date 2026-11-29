#!/usr/bin/env bash
# 微信视频号 API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the WeChat Channels API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search 咖啡
#   bash examples/curl.sh profile v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder
#   bash examples/curl.sh user_posts v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder
#   bash examples/curl.sh video <video id>                                                                                  # posts 结果里的 id / the id from a posts result
#   bash examples/curl.sh comments <video id>                                                                               # posts 结果里的 id / the id from a posts result
#
# 翻页：把响应里的 next_page_token 放进 params.page_token 再调一次，每页算一次调用。
# Next page: send the response's next_page_token back as params.page_token. Each page is one call.
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|user_posts|video|comments> <value>"}
value=${2:?"value: a keyword, an account id or a video id"}

case "$action" in
  search)               params="{\"keyword\":\"$value\"}" ;;
  profile | user_posts) params="{\"username\":\"$value\"}" ;;
  video | comments)     params="{\"object_id\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, profile, user_posts, video or comments)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"wechat_channels\",\"action\":\"$action\",\"params\":$params}"
echo
