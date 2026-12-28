"""US10641990B2/embodiment-1: miniature camera lens, 6 elements, 3.803 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.803 / 2.1
HALF_FIELD = 38.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.374, 0.24, (1.7174, 29.5)),
    (1.764, 0.048, None),
    (1.764, 0.617, (1.5445, 55.99)),
    (-8.915, 0.631, None),  # 5
    (-6.204, 0.495, (1.651, 21.51)),
    (11.126, 0.21, None),
    (-2.482, 0.471, (1.713, 53.94)),
    (-1.69, 0.035, None),
    (4.119, 0.617, (1.5352, 56.09)),  # 10
    (-6.584, 0.656, None),
    (-1.82, 0.24, (1.5352, 56.09)),
    (5.862, 0.181, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.864, -3.1456e-04, -3.2733e-02, -3.5064e-02, 4.0885e-02, 2.9175e-02, -8.5169e-02, 4.4946e-02),
    3: (-4.491, 1.0266e-02, -2.9238e-02, -7.2329e-02, 1.0232e-01, -4.0799e-02, -2.4502e-02, 2.2251e-02),
    4: (-3.0578, 5.5029e-02, 5.6063e-03, -3.2038e-02, 3.652e-02, -6.2861e-03, -4.1815e-03, -2.8266e-04),
    5: (0.0, -3.4241e-02, 4.0744e-03, 2.9171e-02, -3.5686e-02, 3.4827e-02, -1.9472e-02, 1.1754e-03),
    6: (0.0, -1.753e-01, 1.2686e-02, 4.1271e-02, -7.6812e-02, 1.1735e-02, 6.7236e-02, -4.5026e-02),
    7: (0.0, -1.3424e-01, 4.6913e-02, -1.2034e-02, 3.9571e-03, 2.5495e-03, -1.4893e-03, 3.1462e-04),
    8: (1.7865, 4.4973e-02, -1.5157e-02, 1.7987e-02, 1.5622e-03, -1.6615e-03, -1.8034e-04, 3.4612e-04),
    9: (-3.0655, -4.7587e-02, 9.2549e-03, 6.1893e-03, -1.1168e-03, -1.0528e-04, 2.7232e-04, -4.3302e-05),
    10: (0.0, -2.8752e-02, 1.785e-03, 4.6768e-04, -2.1386e-04, -3.3098e-05, 5.2638e-06, -7.9729e-07),
    11: (0.0, 3.8606e-03, 2.1119e-03, 4.3123e-04, -1.1727e-04, -4.2402e-05, -1.699e-06, 1.5773e-06),
    12: (-3.6303, -3.1006e-02, 5.4084e-03, 6.5373e-04, -7.2754e-05, -1.1012e-05, -1.1925e-06, 4.809e-07),
    13: (1.4584, -2.583e-02, 1.8743e-03, 2.3392e-05, -1.6253e-05, -2.8903e-06, 1.816e-08, 4.2975e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10641990B2/embodiment-1")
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
