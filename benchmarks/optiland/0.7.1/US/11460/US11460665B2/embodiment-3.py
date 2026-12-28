"""US11460665B2/embodiment-3: miniature camera lens, 7 elements, 5.988 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.988 / 1.9
HALF_FIELD = 33.255

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.431, None),  # 1: stop
    (2.363, 0.592, (1.5439, 55.95)),
    (3.039, 0.176, None),
    (4.365, 0.925, (1.5439, 55.95)),
    (-7.205, 0.055, None),  # 5
    (-12.759, 0.243, (2.154, 17.15)),
    (-22.701, 0.035, None),
    (77.03, 0.23, (1.6397, 23.53)),
    (7.437, 0.414, None),
    (6.126, 1.528, (1.615, 25.92)),  # 10
    (7.326, 0.586, None),
    (9.658, 0.975, (2.154, 17.15)),
    (4.88, 0.286, None),
    (4.476, 0.542, (1.615, 25.92)),
    (3.661, 0.082, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -9.8397e-03, -3.623e-03, 1.702e-03, -1.4011e-03, 8.2336e-05, 1.6597e-05, 1.0165e-05),
    3: (0.0, -3.6313e-02, -9.3045e-03, 7.4397e-04, -6.7977e-04, 6.1574e-04, -1.789e-05, 3.2179e-05),
    4: (0.0, -4.1898e-02, -9.9771e-03, 5.402e-04, 2.3545e-03, -1.975e-04, -9.4043e-06, 1.738e-05),
    5: (0.0, -2.2685e-02, 7.0714e-04, 1.1326e-03, -2.7361e-04, -4.9944e-05, 5.4149e-06, 8.0875e-06),
    6: (0.0, 2.3421e-02, -3.1055e-02, 4.026e-02, -5.2299e-02, 3.4108e-02, -9.9569e-03, 1.0781e-03),
    7: (0.0, -2.1471e-02, 5.4263e-02, -9.2305e-02, 7.6158e-02, -3.3657e-02, 8.2695e-03, -9.4345e-04),
    8: (0.0, -1.2599e-01, 2.0936e-01, -2.5545e-01, 2.2604e-01, -1.1791e-01, 3.2381e-02, -3.7739e-03),
    9: (0.0, -6.1084e-02, 6.4819e-02, -2.9077e-02, 4.6927e-03, 2.7111e-03, -2.1292e-03, 4.0077e-04),
    10: (0.0, -3.4497e-02, 2.2436e-02, -3.3739e-02, 2.8682e-02, -1.5026e-02, 4.2714e-03, -5.2891e-04),
    11: (0.0, -1.5594e-02, 5.5073e-03, -2.1724e-03, 1.9829e-04, 6.0073e-05, -2.0361e-05, 1.6186e-06),
    12: (0.0, -3.7656e-02, 3.46e-03, 2.0439e-03, -1.7618e-03, 4.9033e-04, -6.7187e-05, 3.8358e-06),
    13: (0.0, -6.0842e-02, 1.7651e-02, -4.5366e-03, 8.2083e-04, -9.4916e-05, 6.1655e-06, -1.704e-07),
    14: (0.0, -1.1002e-01, 2.0661e-02, -1.4772e-04, -4.6502e-04, 6.6431e-05, -3.7584e-06, 7.0523e-08),
    15: (0.0, -7.8399e-02, 1.7278e-02, -2.5076e-03, 2.349e-04, -1.4227e-05, 4.9972e-07, -8.2062e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460665B2/embodiment-3")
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
