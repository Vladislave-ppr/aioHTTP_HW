from aiohttp import web
from datetime import datetime

ads = []
next_id = 1

async def create_ad(request):
    global next_id
    data = await request.json()
    ad = {
        "id": next_id,
        "title": data.get("title"),
        "description": data.get("description"),
        "created_at": datetime.utcnow().isoformat(),
        "owner": data.get("owner")
    }
    ads.append(ad)
    next_id += 1
    return web.json_response(ad, status=201)

async def get_ad(request):
    ad_id = int(request.match_info['ad_id'])
    ad = next((a for a in ads if a["id"] == ad_id), None)
    if not ad:
        return web.json_response({"error": "Ad not found"}, status=404)
    return web.json_response(ad)

async def delete_ad(request):
    global ads
    ad_id = int(request.match_info['ad_id'])
    ad = next((a for a in ads if a["id"] == ad_id), None)
    if not ad:
        return web.json_response({"error": "Ad not found"}, status=404)
    ads = [a for a in ads if a["id"] != ad_id]
    return web.json_response({"message": f"Ad {ad_id} deleted"}, status=200)

app = web.Application()
app.router.add_post("/ads", create_ad)
app.router.add_get("/ads/{ad_id}", get_ad)
app.router.add_delete("/ads/{ad_id}", delete_ad)

if __name__ == '__main__':
    web.run_app(app, host="127.0.0.1", port=8080)
