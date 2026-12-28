"""US11194123B2/embodiment-3: miniature camera lens, 7 elements, 6.182 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.182 / 1.9
HALF_FIELD = 34.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.479, None),  # 1: stop
    (2.432, 0.493, (1.5439, 55.95)),
    (3.183, 0.429, None),
    (4.055, 1.033, (1.5439, 55.95)),
    (-5.898, 0.055, None),  # 5
    (-11.042, 0.23, (2.154, 17.15)),
    (-18.686, 0.035, None),
    (5.928, 0.23, (1.6613, 20.37)),
    (3.339, 0.601, None),
    (-15.231, 0.31, (2.154, 17.15)),  # 10
    (-11.045, 0.518, None),
    (17.374, 1.703, (1.5672, 37.49)),
    (3.546, 0.344, None),
    (4.876, 0.589, (1.5439, 55.95)),
    (3.988, 0.101, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.7246e-03, -3.9562e-03, 1.581e-03, -1.1771e-03, 2.6059e-04, 9.0373e-06, -4.6544e-06),
    3: (0.0, -1.5479e-02, -4.2554e-03, 5.8931e-04, -4.4604e-04, 4.3423e-04, -1.0278e-04, 1.7718e-05),
    4: (0.0, -1.9677e-02, -3.9862e-03, -1.2587e-03, 1.2868e-03, -1.2861e-04, -3.0841e-05, 7.5883e-06),
    5: (0.0, -2.1011e-02, 8.5512e-05, 1.1261e-03, -3.9898e-04, 7.4106e-05, -1.1129e-05, 1.9638e-06),
    6: (0.0, 2.2321e-02, -3.6267e-02, 2.4654e-02, -1.3961e-02, 6.2862e-03, -1.4752e-03, 1.3341e-04),
    7: (0.0, 1.1397e-02, -3.8505e-02, 3.9112e-02, -2.1645e-02, 7.325e-03, -1.2978e-03, 9.2449e-05),
    8: (0.0, -8.2046e-02, 3.2404e-02, 2.7718e-02, -2.1272e-02, 4.6958e-03, -4.3771e-05, -8.735e-05),
    9: (0.0, -5.9172e-02, 4.1719e-02, -8.4112e-03, 4.9967e-04, -2.5671e-04, 1.1332e-04, -2.6528e-05),
    10: (0.0, -3.68e-03, 1.7967e-02, -9.8365e-03, 1.0288e-03, 7.8169e-04, -3.293e-04, 3.2543e-05),
    11: (0.0, -1.5508e-02, 2.1945e-02, -6.3667e-03, -2.6391e-03, 2.4205e-03, -7.2082e-04, 7.7874e-05),
    12: (0.0, -6.4258e-02, 2.138e-02, -9.6737e-03, 3.0168e-03, -8.1315e-04, 1.3157e-04, -1.0491e-05),
    13: (0.0, -5.7958e-02, 1.3898e-02, -3.4979e-03, 6.186e-04, -6.84e-05, 4.2293e-06, -1.1413e-07),
    14: (0.0, -6.8945e-02, 7.3921e-03, 9.1099e-04, -2.9723e-04, 2.9224e-05, -1.2599e-06, 1.7905e-08),
    15: (0.0, -5.1447e-02, 6.3153e-03, -1.4368e-04, -5.1192e-05, 5.8153e-06, -2.5236e-07, 3.8096e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11194123B2/embodiment-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
