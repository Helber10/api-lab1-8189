import os
from flask import Flask, jsonify, request

app = Flask(__name__)

LAB_ID = os.getenv("LAB_ID", "aluno-8189")
ITEMS = {}


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": f"api-lab1-{LAB_ID}",
        "stateless": True,
    }), 200


@app.put("/itens/<item_id>")
def upsert_item(item_id):
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or not str(payload.get("nome", "")).strip():
        return jsonify({
            "error": "invalid_payload",
            "message": "Campo 'nome' e obrigatorio.",
            "device_id": f"dev-{LAB_ID}",
        }), 400

    record = {
        "id": item_id,
        "nome": payload["nome"].strip(),
        "device_id": f"dev-{LAB_ID}",
    }
    ITEMS[item_id] = record
    return jsonify(record), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
