"""US11314058B2/embodiment-3: miniature camera lens, 6 elements, 3.682 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.682 / 1.87
HALF_FIELD = 38.345

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.352, None),  # 1: stop
    (1.597, 0.613, (1.5457, 55.95)),
    (1.879, 0.055, None),
    (1.506, 0.211, (1.6672, 20.41)),
    (1.421, 0.201, None),  # 5
    (4.001, 0.512, (1.5457, 55.95)),
    (3.574, 0.038, None),
    (3.343, 0.349, (1.5456, 56.03)),
    (-52.68, 0.445, None),
    (3.411, 0.331, (1.5457, 55.95)),  # 10
    (-96.768, 0.385, None),
    (3.365, 0.632, (1.5456, 56.03)),
    (1.256, 0.352, None),
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.357, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.68169, -2.6687e-02, 3.8814e-02, -1.4874e-01, 2.8506e-01, -3.0349e-01, 1.643e-01, -3.2775e-02),
    3: (-19.591, -1.092e-01, 2.2385e-01, -2.7841e-01, 3.9313e-01, -2.3557e-01, -6.0795e-02, 6.3847e-02),
    4: (-3.9507, -4.2002e-01, 5.2151e-01, -2.6899e-01, 1.9983e-03, 6.6495e-02, -1.4965e-01, 6.1894e-02),
    5: (-1.3004, -2.1086e-01, 3.0377e-01, -4.4812e-01, 1.2461e+00, -2.2951e+00, 1.9484e+00, -6.8145e-01),
    6: (4.3786, -7.5869e-02, -1.5462e-02, 1.4771e-01, -8.0782e-01, 1.4875e+00, -1.2881e+00, 4.1805e-01),
    7: (-55.084, -3.5342e-01, -1.2681e-01, 1.4421e+00, -2.624e+00, 2.3266e+00, -1.0519e+00, 2.3512e-01),
    8: (3.6641, -6.4642e-01, 4.3062e-01, 1.3081e-01, 4.383e-01, -1.7067e+00, 1.6131e+00, -4.938e-01),
    9: (2131.9, -2.5607e-01, 4.9029e-02, 3.074e-01, -3.926e-01, 1.9469e-01, -5.1616e-02, 7.0299e-03),
    10: (-24.424, -4.7813e-03, -1.5339e-01, -6.626e-02, 3.2886e-01, -3.1417e-01, 1.3104e-01, -2.0374e-02),
    11: (3039.2, -7.9992e-02, -1.1564e-02, -8.466e-02, 1.4421e-01, -7.4729e-02, 1.6086e-02, -1.1308e-03),
    12: (-44.178, -3.0259e-01, 1.274e-01, 2.0487e-03, -1.4468e-02, 4.0874e-03, -4.1891e-04, 1.4819e-06),
    13: (-4.6893, -1.7311e-01, 1.1665e-01, -4.9926e-02, 1.3688e-02, -2.355e-03, 2.3111e-04, -9.8535e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314058B2/embodiment-3")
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
