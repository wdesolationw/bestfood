"""Beginner how-to guides for cooking steps: which guide each step needs (from the English texts;
steps are index-aligned across languages). build.py stores the result as recipe["hw"] = [[guide ids] per step].
A guide is shown once per recipe, at the first step that needs it; at most 2 guides per step.
The guide texts live in data/langs/<code>.json under "how": {id: [title, [steps]]}."""
import re
# (id, pattern) in priority order: specific techniques first, general kitchen skills last.
GUIDES = [
    ("eggs", r"\b(boil\w*|hard-boil\w*|soft-boil\w*)\b[^.]*\beggs?\b|\beggs?\b[^.]*\b(boil\w*|hard-boiled|soft-boiled)\b"),
    ("pasta", r"\b(pasta|spaghetti|penne|noodles|soba|macaroni|fusilli)\b[^.]*\b(boil|cook|al dente|package)|\b(boil|cook)\w*\b[^.]*\b(pasta|spaghetti|noodles|soba)\b"),
    ("rice", r"\b(cook|boil|simmer|rinse)\w*\b[^.]*\brice\b(?! (noodles|paper|cakes?|flour))|\brice\b(?! (noodles|paper|cakes?|flour))[^.]*\b(cook|boil|simmer|absorbed)"),
    ("grains", r"\b(cook|boil|simmer|rinse)\w*\b[^.]*\b(buckwheat|bulgur|quinoa|millet|couscous|lentils|barley|pearl barley)\b|\b(buckwheat|bulgur|quinoa|millet|couscous|lentils|barley)\b[^.]*\b(cook|boil|simmer|absorbed|pour boiling)"),
    ("potato", r"\b(boil|cook)\w*\b[^.]*\bpotato|\bpotato\w*\b[^.]*\b(boil|tender|mash)"),
    ("porridge", r"\b(porridge|oatmeal|semolina)\b|\boats\b[^.]*\b(cook|simmer|boil|milk)"),
    ("omelet", r"\b(omelet|omelette|scramble\w*|frittata)\b|\bwhisk\w*\b[^.]*\beggs?\b"),
    ("pancake", r"\b(pancakes?|fritters?|syrniki|crepes?|flip)\b|\bbatter\b"),
    ("mince", r"\b(mince|ground (beef|turkey|chicken|meat|pork))\b[^.]*\b(fry|brown|cook|break)|\bbreak\w*\b[^.]*\blumps\b|\b(brown|fry|cook)\w*\b[^.]{0,40}\b(beef|turkey|meat|pork)\b[^.]{0,60}\b(break\w*|crumbl\w*)"),
    ("steak", r"\bsteaks?\b"),
    ("fish", r"\b(salmon|fish|cod|hake|pollock|tilapia|trout|white fish)\b[^.]{0,50}\b(bake|fry|sear|cook|flakes|done)"),
    ("shrimp", r"\b(shrimps?|prawns?|squid)\b[^.]*\b(fry|cook|boil|pink)"),
    ("chicken", r"\b(chicken|turkey|breasts?|thighs?|fillets?)\b[^.]{0,60}\b(done|juices?|thickest|cooked through|no longer pink|white inside)|\b(thickest|juices? run clear|no longer pink)\b"),
    ("oven", r"\b(preheat|oven|bake|baking|roast)\w*\b"),
    ("simmer", r"\b(simmer\w*|stew\w*|braise\w*)\b|\blow heat\b[^.]*\bcover|\bcover\w*\b[^.]*\blow heat"),
    ("soup", r"\b(soup|stock|broth)\b[^.]*\b(boil|simmer|pour|cook)|\bbring\b[^.]*\bto (a )?boil\b"),
    ("steam", r"\bsteam\w*\b"),
    ("fry", r"\b(fry|fries|frying|sear\w*|saut\w+|skillet|frying pan|pan-fry)\b|\bheat\b[^.]*\b(oil|butter|pan)\b"),
    ("blender", r"(?<!garlic )(?<!spice )(?<!seasoning )(?<!herb )\bblend(er|ed|ing)?\b|\bpur[eé]e\b"),
    ("onion", r"\bonions?\b[^.,;]{0,25}\b(chop|dice|slice|cut|rings|finely)|\b(chop|dice|slice)\w*\b[^.;]{0,30}\bonions?\b"),
    ("garlic", r"\bgarlic\b[^.,;]{0,20}\b(chop|crush|mince|grate|press|finely)|\b(chop|crush|mince|grate)\w*\b[^.,;]{0,20}\bgarlic\b"),
    ("knife", r"\b(dice|cubes?|strips|julienne|matchsticks|chop|slice)\w*\b|\bcut\b[^.]{0,30}\b(into|in half|pieces|lengthwise)\b"),
    ("grate", r"\bgrat(e|ed|ing)\b"),
    ("thaw", r"\b(thaw|defrost)\w*\b"),
    ("marinate", r"\bmarinat\w*\b"),
    ("dough", r"\b(dough|knead\w*)\b"),
    ("taste", r"\b(to taste|taste and|season with salt|adjust)\b"),
    ("store", r"\b(containers?|refrigerate|fridge|meal prep)\b"),
]
RX = [(g, re.compile(p, re.I)) for g, p in GUIDES]
ORDER = {g: i for i, (g, _) in enumerate(GUIDES)}

def step_howto(rec, en):
    steps = en["rec"][str(rec["id"])][3]
    seen, out = set(), []
    for s in steps:
        s = re.sub(r"^\[\[.+?\]\]\s*", "", s)
        hit = [g for g, rx in RX if g not in seen and rx.search(s)][:2]
        seen.update(hit)
        out.append(hit)
    return out
