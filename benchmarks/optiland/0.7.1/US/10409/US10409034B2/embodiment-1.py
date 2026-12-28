"""US10409034B2/embodiment-1: miniature camera lens, 6 elements, 4.455 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.455 / 2.2
HALF_FIELD = 41.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.716, 0.593, (1.5439, 55.95)),
    (10.372, 0.049, None),
    (6.21, 0.27, (1.6448, 22.44)),
    (2.883, 0.472, None),  # 5
    (-304.22, 0.531, (1.5439, 55.95)),
    (-5.97, 0.231, None),
    (-3.839, 0.414, (1.6355, 23.97)),
    (-10.307, 0.318, None),
    (3.149, 0.442, (1.713, 53.87)),  # 10
    (-74.922, 0.889, None),
    (-1.435, 0.289, (1.713, 53.87)),
    (-5.801, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30075, 5.9954e-03, 5.5409e-04, -1.799e-02, 3.9824e-03, -4.0735e-03, 6.7712e-03, -1.0217e-02),
    3: (44.11, -1.2426e-01, 1.1171e-01, -3.7375e-02, -4.1286e-02, 4.0891e-03, 7.3421e-03, -1.4803e-03),
    4: (24.396, -1.4103e-01, 1.8545e-01, -6.4095e-02, -3.2487e-02, 4.2252e-03, 1.2035e-02, -7.9835e-04),
    5: (4.9714, -4.3984e-02, 8.8527e-02, -4.1879e-02, 1.2597e-02, -2.2458e-02, 5.3557e-02, -3.1391e-02),
    6: (0.0, -7.1876e-02, -1.7455e-02, -1.3451e-02, -2.0782e-02, 2.8572e-02, -1.9837e-02, 1.5487e-02),
    7: (-36.693, -7.4896e-02, -2.7383e-02, 6.9682e-03, 6.2247e-03, -1.3247e-02, 7.9894e-03, -7.0454e-04),
    8: (-38.887, -1.1461e-01, 7.653e-02, -1.5049e-02, -4.5049e-04, 2.2248e-03, -1.2938e-03, 1.7931e-04),
    9: (-11.724, -1.176e-01, 5.8453e-02, -1.0572e-03, -2.0697e-03, -3.0839e-04, 1.1337e-04, -1.9806e-06),
    10: (-1.363, -5.894e-02, 1.1384e-03, -3.0439e-04, -9.2598e-04, 5.9189e-04, -1.92e-04, 2.3091e-05),
    11: (0.0, 2.8802e-02, -3.0707e-02, 8.947e-03, -1.6191e-03, 1.7777e-04, -1.4091e-05, 8.6389e-07),
    12: (-1.5659, 2.3536e-02, -1.5562e-02, 5.8205e-03, -9.9131e-04, 8.9466e-05, -4.2384e-06, 8.5825e-08),
    13: (-19.934, 3.7995e-03, -8.2481e-03, 2.6978e-03, -5.1284e-04, 5.2828e-05, -2.6883e-06, 6.0296e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409034B2/embodiment-1")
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
