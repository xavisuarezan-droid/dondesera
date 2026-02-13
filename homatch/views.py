from __future__ import annotations

from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods


# =========================
# AVATARS
# =========================
AVATARS = [
    {"id": "a1", "name": "Meri Enamorada", "img": "img/avatars/avatar1.webp.png"},
    {"id": "a2", "name": "Meri Runner", "img": "img/avatars/avatar2.webp.png"},
    {"id": "a3", "name": "Meri Buscadora", "img": "img/avatars/avatar3.webp.png"},
    {"id": "a4", "name": "Meri Estudiosa", "img": "img/avatars/avatar4.webp.png"},
]


# =========================
# CONFIG POR AVATAR
# =========================
GAME_BY_AVATAR = {
    "a1": {
        "hangman": {
            "title": "Nivel 1 · Colgado",
            "speech": "María… si descifras esto, entramos. 😼",
            "question": "¿Nombre del chiringuito de Santa Susana de nuestra sexta cita?",
            "answer": "MOLOKO",
            "max_wrong": 6,
            "hints": [
                "Empieza por M.",
                "Will Housing",
                "La 3ª letra es L.",
                "Acaba en KO.",
                "Lo dijimos justo al sentarnos.",
            ],
        },
        "lock2": {
            "title": "Nivel 2 · Línea del tiempo",
            "speech": "Ahora… ordénalo. Quiero ver si recuerdas nuestra historia 😼",
            "prompt": "Arrastra las 3 cartas y colócalas en orden cronológico (de antes a más tarde). Luego pulsa “Desbloquear”.",
            "correct": ["HORTA", "CALA_BANYS", "MNAC"],
            "cards": [
                {"id": "HORTA", "title": "Laberint d'Horta", "sub": "Aunque ya habías ido, conmigo fue diferente", "emoji": "🌿"},
                {"id": "CALA_BANYS", "title": "Cala Banys", "sub": "Ese momento con el mar…", "emoji": "🌊"},
                {"id": "MNAC", "title": "MNAC", "sub": "Y la pizza que nos comimos mirando la ciudad", "emoji": "🏛️"},
            ],
        },
        "catch3": {
            "title": "Nivel 3 · Caza-palabras",
            "speech": "Última prueba… Atrapa SOLO nuestras palabras 😼",
            "prompt": "Arrastra la cesta y atrapa todas las palabras nuestras. No se repite ninguna.",
            "ours": ["Kirita", "Gordita", "And yu ru know it", "I love him", "siento cosas de mujer"],
            "decoys": [
                "Sexygyal", "BabyQueen", "Hotstuff", "Mamichula", "Sugar daddy", "Toxic love",
                "Gymbro", "Crush mode", "Rizzlord", "NPC vibes", "Sigma mode", "Wifey material"
            ],
            "max_bad": 2,
        },
    },

    "a2": {
        "hangman": {
            "title": "Nivel 1 · Colgado",
            "speech": "Runner… esto se abre con memoria 😼",
            "question": "¿Dónde fue la ruta que más me gustó?",
            "answer": "ESCALDES",
            "max_wrong": 6,
            "hints": [
                "Está en Andorra.",
                "Empieza por E.",
                "Tiene 8 letras.",
                "La 4ª es A.",
                "Nos sonó a nombre elegante.",
            ],
        },
        "lock2": {
            "title": "Nivel 2 · Línea del tiempo",
            "speech": "Ordena las rutas. Fácil… si lo viviste 😼",
            "prompt": "Arrastra las 3 cartas y colócalas en orden cronológico (de antes a más tarde). Luego pulsa “Desbloquear”.",
            "correct": ["ANDORRA", "PANORAMIC", "DOCE_CAMINOS"],
            "cards": [
                {"id": "ANDORRA", "title": "Andorra", "sub": "Nos perdimos...", "emoji": "🏔️"},
                {"id": "PANORAMIC", "title": "Panoramic", "sub": "La de las vistas", "emoji": "🌄"},
                {"id": "DOCE_CAMINOS", "title": "12 caminos", "sub": "Y mi bota llego a la 11", "emoji": "🥾"},
            ],
        },
        "catch3": {
            "title": "Nivel 3 · Caza-palabras",
            "speech": "Última prueba. Solo lo nuestro 😼",
            "prompt": "Atrapa todas las palabras nuestras. No se repite ninguna.",
            "ours": ["Déjame dormir", "¿volvemos ya?", "en verdad ha rentao", "espera, que pongo strava", "¿es por aquí?"],
            "decoys": [
                "Bro, pace", "Modo cardio", "Sube story", "Ruta random",
                "GPS roto", "Piernas de acero", "Energía de lunes", "Café y kms", "Ultra vibes",
                "No pain no gain", "Turbo mode"
            ],
            "max_bad": 2,
        },
    },

    "a3": {
        "hangman": {
            "title": "Nivel 1 · Colgado",
            "speech": "Buscadora… dime dónde pasó 😼",
            "question": "¿Dónde Meri se torció el tobillo?",
            "answer": "VERONA",
            "max_wrong": 6,
            "hints": [
                "Ciudad italiana.",
                "Tiene 5 letras.",
                "Empieza por V.",
                "La 3ª es R.",
                "Suena romántica (pero dolió).",
            ],
        },
        "lock2": {
            "title": "Nivel 2 · Línea del tiempo",
            "speech": "Ordena los viajes. No me falles 😼",
            "prompt": "Arrastra las 3 cartas y colócalas en orden cronológico (de antes a más tarde). Luego pulsa “Desbloquear”.",
            "correct": ["AMETLLA", "CAMBRILS", "CAMPING_ESTARTIT"],
            "cards": [
                {"id": "AMETLLA", "title": "Ametlla de Mar", "sub": "Verás tu pa aparcar", "emoji": "🐚"},
                {"id": "CAMBRILS", "title": "Cambrils", "sub": "No quiero hablar de lo del tagliatella", "emoji": "🌅"},
                {"id": "CAMPING_ESTARTIT", "title": "Camping Estartit", "sub": "Me encantó", "emoji": "🏕️"},
            ],
        },
        "catch3": {
            "title": "Nivel 3 · Caza-palabras",
            "speech": "Última. Atrapa solo las frases nuestras 😼",
            "prompt": "Atrapa todas las palabras nuestras. No se repite ninguna.",
            "ours": [
                "¡Xavi busca algo tio!",
                "siempre hago yo todo",
                "somos pobres",
                "quiero jacuzzi",
                "uy que mala pinta las reseñas",
            ],
            "decoys": [
                "Booking vibes", "Oferta flash",
                "Modo turista", "Premium only", "Suite 5 estrellas", "Todo incluido", "No worries",
                "Mapa abierto", "Aventuras random"
            ],
            "max_bad": 2,
        },
    },

    "a4": {
        "hangman": {
            "title": "Nivel 1 · Colgado",
            "speech": "Estudiosa… a ver esa nota 😼",
            "question": "¿Qué calificación saca Meri cuando dice que le ha ido mal un examen?",
            "answer": "EXCELENTE",
            "max_wrong": 6,
            "hints": [
                "Es irónico.",
                "Empieza por E.",
                "Tiene 9 letras.",
                "Suena a matrícula moral.",
                "Es lo contrario de “fatal”.",
            ],
        },
        "lock2": {
            "title": "Nivel 2 · Prioridades",
            "speech": "Ordena lo que más le preocupa… de más a menos 😼",
            "prompt": "Arrastra las 3 cartas y colócalas en el orden correcto (de más a menos preocupación). Luego pulsa “Desbloquear”.",
            "correct": ["EXAMENES_FINALES", "XAVI", "POBREZA_MUNDIAL"],
            "cards": [
                {"id": "EXAMENES_FINALES", "title": "Exámenes finales", "sub": "Nivel: máxima alerta", "emoji": "📚"},
                {"id": "XAVI", "title": "Xavi", "sub": "¡Que guapo es!", "emoji": "🫶"},
                {"id": "POBREZA_MUNDIAL", "title": "Pobreza mundial", "sub": "¿Acaso sale en el examen?", "emoji": "🌍"},
            ],
        },
        "catch3": {
            "title": "Nivel 3 · Caza-palabras",
            "speech": "Último test: solo frases reales 😼",
            "prompt": "Atrapa todas las palabras nuestras. No se repite ninguna.",
            "ours": [
                "Me ha salido fatal",
                "voy a aprobar x10",
                "¿me hago un ultimo repaso?",
                "¿porque no suben las notas?",
                "Dejo de fumar",
            ],
            "decoys": [
                "Plan perfecto", "Voy sobrada", "Me da igual", "Ni estudio",
                "Lo dejo para mañana", "No pasa nada", "Todo controlado", "Relax total", "Easy peasy",
                "Sin estrés", "Aprobado fijo"
            ],
            "max_bad": 2,
        },
    },
}


# =========================
# HELPERS
# =========================
def _get_avatar_obj(avatar_id: str | None):
    for a in AVATARS:
        if a["id"] == avatar_id:
            return a
    return None


def _get_cfg(avatar_id: str) -> dict:
    return GAME_BY_AVATAR.get(avatar_id) or GAME_BY_AVATAR["a1"]


# ---------- HANGMAN state ----------
def _hm_init(request, cfg: dict):
    request.session["hm_answer"] = cfg["answer"].upper()
    request.session["hm_guessed"] = []
    request.session["hm_wrong"] = 0
    request.session["hm_hint_i"] = 0
    request.session["hm_won"] = False


def _hm_mask(word: str, guessed: set[str]) -> str:
    return " ".join([ch if ch in guessed else "_" for ch in word])


def _hm_clear(request):
    for k in ("hm_answer", "hm_guessed", "hm_wrong", "hm_hint_i", "hm_won"):
        request.session.pop(k, None)


# ---------- LOCK2 state ----------
def _lock2_init(request):
    request.session["lock2_won"] = False


def _lock2_clear(request):
    request.session.pop("lock2_won", None)


# ---------- CATCH3 state ----------
def _catch3_init(request):
    request.session["catch3_won"] = False


def _catch3_clear(request):
    request.session.pop("catch3_won", None)


def _clear_all_minigames(request):
    _hm_clear(request)
    _lock2_clear(request)
    _catch3_clear(request)


# =========================
# VIEWS
# =========================
def start(request):
    request.session.flush()
    request.session["player_name"] = "María"
    request.session["progress"] = 0
    return redirect("avatar")


@require_http_methods(["GET", "POST"])
def avatar(request):
    request.session["player_name"] = request.session.get("player_name", "María")

    if request.method == "POST":
        avatar_id = request.POST.get("avatar_id")
        avatar_obj = _get_avatar_obj(avatar_id)
        if avatar_obj:
            request.session["avatar_id"] = avatar_id
            request.session["progress"] = 1

            _clear_all_minigames(request)
            cfg = _get_cfg(avatar_id)

            _hm_init(request, cfg["hangman"])
            _lock2_init(request)
            _catch3_init(request)

            return redirect("step", n=1)

    return render(request, "home/avatar.html", {
        "player": request.session["player_name"],
        "avatars": AVATARS,
    })


@require_http_methods(["GET", "POST"])
def step(request, n: int):
    player = request.session.get("player_name", "María")
    avatar = _get_avatar_obj(request.session.get("avatar_id"))
    if not avatar:
        return redirect("avatar")

    if n not in (1, 2, 3):
        return redirect("final")

    total = 3
    reached = max(int(request.session.get("progress", 1)), 1)
    request.session["progress"] = reached
    progress_pct = int((max(reached, n) / total) * 100)

    cfg_all = _get_cfg(avatar["id"])

    # ===== ATRÁS REAL =====
    if request.method == "POST" and request.POST.get("action") == "back":
        if n <= 1:
            request.session.pop("avatar_id", None)
            request.session["progress"] = 0
            _clear_all_minigames(request)
            return redirect("avatar")
        return redirect("step", n=n - 1)

    # =========================================================
    # STEP 1: HANGMAN
    # =========================================================
    if n == 1:
        cfg = cfg_all["hangman"]
        if not request.session.get("hm_answer"):
            _hm_init(request, cfg)

        answer = (request.session.get("hm_answer") or cfg["answer"]).upper()
        guessed = set([x.upper() for x in request.session.get("hm_guessed", [])])
        wrong = int(request.session.get("hm_wrong", 0))
        hint_i = int(request.session.get("hm_hint_i", 0))
        won = bool(request.session.get("hm_won", False))

        error = None
        lose = False

        if request.method == "POST":
            action = request.POST.get("action", "")

            # ✅ FIX DEFINITIVO:
            # Como letras/pistas se gestionan con JS sin POST, el servidor puede no saber que "ganaste".
            # Si el usuario pulsa "Continuar", pasamos SIEMPRE a step 2.
            if action == "continue":
                request.session["hm_won"] = False
                request.session["progress"] = max(int(request.session.get("progress", 1)), 2)
                return redirect("step", n=2)

            if action == "hint" and not won:
                hint_i = min(hint_i + 1, len(cfg["hints"]))
                request.session["hm_hint_i"] = hint_i

            if action == "guess_word" and not won:
                word = (request.POST.get("word") or "").strip().upper()
                if word:
                    if word == answer:
                        guessed = set(answer)
                        request.session["hm_guessed"] = sorted(list(guessed))
                        request.session["hm_won"] = True
                        request.session["progress"] = max(int(request.session.get("progress", 1)), 2)
                        won = True
                    else:
                        wrong += 1
                        request.session["hm_wrong"] = wrong
                        error = "No… esa no es. 😼"

        masked = _hm_mask(answer, guessed)
        lose = wrong >= int(cfg["max_wrong"])

        return render(request, "home/step_hangman.html", {
            "player": player,
            "avatar": avatar,
            "n": n,
            "total": total,
            "progress_pct": progress_pct,

            "title": cfg["title"],
            "speech": cfg["speech"],
            "question": cfg["question"],

            "masked": masked,
            "wrong": wrong,
            "max_wrong": int(cfg["max_wrong"]),
            "hints": cfg["hints"][:hint_i],
            "guessed": guessed,
            "letters": list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),

            "error": error,
            "lose": lose,
            "won": won,

            # para tu JS (data-answer / hints)
            "answer_js": answer,
            "hints_js": "||".join(cfg["hints"]),
        })

    # =========================================================
    # STEP 2: LOCK2
    # =========================================================
    if n == 2:
        cfg = cfg_all["lock2"]
        if request.session.get("lock2_won") is None:
            _lock2_init(request)

        won = bool(request.session.get("lock2_won", False))
        error = None

        if request.method == "POST":
            action = request.POST.get("action", "check")

            if won and action == "continue":
                request.session["lock2_won"] = False
                request.session["progress"] = max(int(request.session.get("progress", 1)), 3)
                return redirect("step", n=3)

            if (not won) and action == "check":
                seq = (request.POST.get("sequence") or "").strip()
                picked = [x.strip().upper() for x in seq.split(",") if x.strip()]

                if picked == [x.upper() for x in cfg["correct"]]:
                    request.session["progress"] = max(int(request.session.get("progress", 1)), 3)
                    request.session["lock2_won"] = True
                    won = True
                else:
                    error = "Casi… pero no fue en ese orden 😼"

        return render(request, "home/step_lock2.html", {
            "player": player,
            "avatar": avatar,
            "n": n,
            "total": total,
            "progress_pct": progress_pct,

            "title": cfg["title"],
            "speech": cfg["speech"],
            "prompt": cfg["prompt"],
            "cards": cfg["cards"],

            "error": error,
            "won": won,
        })

    # =========================================================
    # STEP 3: CATCH3 (CTA final -> invitación)
    # =========================================================
    if n == 3:
        cfg = cfg_all["catch3"]
        if request.session.get("catch3_won") is None:
            _catch3_init(request)

        won = bool(request.session.get("catch3_won", False))
        error = None

        if request.method == "POST":
            action = request.POST.get("action", "submit")

            if action == "continue":
                request.session["catch3_won"] = False
                request.session["progress"] = max(int(request.session.get("progress", 1)), 4)
                return redirect("final")

            if action == "submit":
                caught_raw = (request.POST.get("caught") or "").strip()
                bad_raw = (request.POST.get("bad") or "").strip()

                caught = [x.strip() for x in caught_raw.split("|") if x.strip()]
                bad = int(bad_raw) if bad_raw.isdigit() else 999

                ours_set = set(cfg["ours"])
                caught_set = set(caught)

                has_all_ours = ours_set.issubset(caught_set)
                ok_bad = bad <= int(cfg["max_bad"])

                if has_all_ours and ok_bad:
                    request.session["catch3_won"] = True
                    won = True
                else:
                    error = "Casi… te falta alguna de las nuestras o has pillado demasiadas raras 😼"

        return render(request, "home/step_catch3.html", {
            "player": player,
            "avatar": avatar,
            "n": n,
            "total": total,
            "progress_pct": progress_pct,

            "title": cfg["title"],
            "speech": cfg["speech"],
            "prompt": cfg["prompt"],

            "ours": cfg["ours"],
            "decoys": cfg["decoys"],
            "max_bad": int(cfg["max_bad"]),

            "error": error,
            "won": won,
        })


def final(request):
    player = request.session.get("player_name", "María")
    avatar = _get_avatar_obj(request.session.get("avatar_id"))
    if not avatar:
        return redirect("avatar")
    return render(request, "home/final.html", {"player": player, "avatar": avatar})


def reset_game(request):
    request.session.flush()
    return redirect("start")
