"""US10409038B2/embodiment-3: miniature camera lens, 6 elements, 3.794 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.794 / 2.13
HALF_FIELD = 38.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.637, 0.23, (1.5352, 56.09)),
    (1.381, 0.04, None),
    (1.254, 0.995, (1.5445, 55.99)),
    (-3.29, 0.383, None),  # 5
    (-1.736, 0.423, (1.6713, 19.24)),
    (-6.607, 0.209, None),
    (-2.397, 0.235, (1.8513, 40.1)),
    (-2.472, 0.03, None),
    (9.602, 0.971, (1.7738, 47.17)),  # 10
    (-2.836, 0.563, None),
    (-2.113, 0.25, (1.5352, 56.09)),
    (3.559, 0.161, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-38.415, 5.9747e-02, -1.7947e-01, 8.0071e-02, 3.4208e-02, -8.3241e-02, 1.0325e-01, -4.8105e-02),
    3: (-15.445, -1.5385e-01, 2.3067e-02, 5.331e-02, 4.1555e-02, -1.172e-01, 1.7644e-01, -8.7786e-02),
    4: (-9.8778, -2.1894e-02, 2.4481e-02, -6.4627e-04, 6.611e-02, -4.7846e-03, -6.0916e-02, 2.6478e-02),
    5: (-0.71221, -7.6307e-02, 4.5553e-03, -4.2364e-03, -2.6781e-02, 6.8096e-02, -4.7022e-02, 9.5615e-03),
    6: (-1.6992, -1.8934e-01, 1.563e-01, 5.3118e-02, -1.2981e-01, 1.2528e-02, 7.4333e-02, -4.645e-02),
    7: (-14.75, -1.6122e-01, 1.7141e-01, -4.2886e-02, -7.1258e-03, -1.9537e-03, -3.0989e-03, 2.2501e-03),
    8: (1.1483, 4.1312e-02, -8.5448e-03, 2.176e-02, -1.7041e-02, -4.3703e-03, 4.1744e-03, -7.0783e-04),
    9: (-5.877, -1.6063e-03, 8.9472e-03, -3.3332e-04, -7.455e-04, 1.2092e-03, 1.2569e-03, -6.8387e-04),
    10: (21.405, -6.2607e-02, 8.703e-03, -7.8394e-03, 3.7728e-03, -1.3407e-04, 3.4854e-05, -7.346e-05),
    11: (0.45517, 9.7163e-03, -2.2065e-02, 3.8448e-03, -1.6143e-05, -8.637e-05, -8.9874e-06, 1.2136e-05),
    12: (-3.8191, -9.7041e-02, 4.0295e-03, 2.4527e-03, 3.7017e-04, 2.761e-05, -4.4043e-06, -4.3532e-06),
    13: (-21.785, -4.8769e-02, 1.0924e-02, -1.0641e-03, -9.4207e-06, 5.1336e-06, 5.9719e-07, -9.8734e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409038B2/embodiment-3")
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
