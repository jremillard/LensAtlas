"""US4342503A/table-1: two-element catadioptric telescope. 1 unit = 1 mm. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import Material
from optiland.optic import Optic
from optiland.physical_apertures import RadialAperture
from scipy.optimize import minimize_scalar

INF = np.inf
D = 0.5875618
WAVELENGTHS = (0.365, 0.450, D, 0.750, 1.014)
EPD = 4.04
HALF_FIELD = 1.5

R36, R38, R42, R44 = -5.9726, -10.2851, -15.5658, -10.1143
A36 = [0.0, -2.9920e-03, 6.7279e-04, -1.4995e-04, 1.1729e-05]  # starts with r^2
A44 = [0.0, -1.4761e-04, 1.0064e-05, -1.4115e-06, 8.2068e-08]
FRONT, BACK, GAP, BACK_FOCUS = 0.1244, 0.2489, 3.2261, 0.0059


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


def build(image_distance):
    """``image_distance`` is measured from surface 38 on the way out."""
    bk7 = Material("N-BK7", "schott")
    front = {"surface_type": "even_asphere", "coefficients": A36}
    back = {"surface_type": "even_asphere", "coefficients": A44}
    obscured = {"aperture": RadialAperture(EPD / 2, EPD / 4)}
    rows = [
        (R36, FRONT, bk7, {**front, **obscured}),
        (R38, GAP, "air", {}),
        (R42, BACK, bk7, {}),
        (R44, -BACK, "mirror", back),
        (R42, -GAP, "air", {}),
        (R38, -FRONT, bk7, {}),
        (R36, FRONT, "mirror", front),
        (R38, image_distance, "air", {}),
    ]
    lens = Optic("US4342503A/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, material, extra) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            is_stop=i == 1, **extra,
        )  # fmt: skip
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    for angle in (0, HALF_FIELD / 2, HALF_FIELD):
        lens.fields.add(y=angle)
    for w in WAVELENGTHS:
        lens.wavelengths.add(w, is_primary=w == D)
    return lens


printed = GAP + BACK + BACK_FOCUS
lens = build(printed)
focal = abs(value(lens.paraxial.f2()))

def bundle(field):
    """Rays of all wavelengths at the printed image plane: x, y and slopes."""
    parts = []
    for w in WAVELENGTHS:
        rays = lens.trace(0, field / HALF_FIELD, w, 61, "uniform")
        ok = array(rays.i) > 0
        n = array(rays.N)[ok]
        parts.append(np.array([
            array(rays.x)[ok], array(rays.y)[ok], array(rays.L)[ok] / n, array(rays.M)[ok] / n,
        ]))
    return np.concatenate(parts, axis=1)


def diameter(rays, shift):
    x, y = rays[0] + shift * rays[2], rays[1] + shift * rays[3]
    return 2 * np.quantile(np.hypot(x - x.mean(), y - y.mean()), 0.8)


bundles = {field: bundle(field) for field in (0, 0.75, 1.5)}
best = minimize_scalar(
    lambda s: diameter(bundles[0], s), bounds=(-0.2, 0.1), method="bounded",
    options={"xatol": 1e-6},
).x  # fmt: skip
arcsec = {k: math.degrees(diameter(v, best) / focal) * 3600 for k, v in bundles.items()}

refocused = build(printed + best)


def height(angle):
    return abs(value(refocused.trace_generic(0, angle / HALF_FIELD, 0, 0, D).y))


small = 0.01
ideal = height(small) / math.tan(math.radians(small)) * math.tan(math.radians(HALF_FIELD))
print(json.dumps({
    "length_ratio": (FRONT + GAP + BACK + BACK_FOCUS) / focal,
    "image": BACK_FOCUS + best,
    "d80_axis": arcsec[0],
    "d80_field": max(arcsec.values()),
    "distortion": 100 * (height(HALF_FIELD) / ideal - 1),
}))
