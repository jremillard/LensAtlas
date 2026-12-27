"""US11209616B1/embodiment-3: miniature camera lens, 6 elements, 5.474 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.474 / 1.9
HALF_FIELD = 39.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.582, None),  # 1: stop
    (1.956, 0.884, (1.5444, 55.82)),
    (8.04, 0.116, None),
    (9.342, 0.25, (1.67, 19.39)),
    (4.145, 0.412, None),  # 5
    (22.925, 0.4, (1.5661, 37.71)),
    (21.647, 0.229, None),
    (11.2, 0.4, (1.5844, 28.22)),
    (11.507, 0.322, None),
    (18.953, 1.305, (1.5444, 55.82)),  # 10
    (-3.203, 0.551, None),
    (-5.412, 0.6, (1.5346, 55.69)),
    (2.866, 0.46, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.342, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.80427, 5.3368e-03, 5.1051e-02, -1.2949e-01, 1.9633e-01, -1.812e-01, 1.042e-01, -3.6802e-02, 7.3691e-03, -6.5322e-04),
    3: (0.0, -7.0083e-02, 1.9587e-01, -4.8404e-01, 8.0898e-01, -8.7389e-01, 6.0133e-01, -2.5483e-01, 6.0623e-02, -6.2047e-03),
    4: (0.0, -7.004e-02, 1.6725e-01, -3.0903e-01, 5.0882e-01, -5.9025e-01, 4.4901e-01, -2.1205e-01, 5.6448e-02, -6.4935e-03),
    5: (0.0, -2.8393e-02, 1.3949e-01, -3.1404e-01, 6.6975e-01, -9.5183e-01, 8.6487e-01, -4.7929e-01, 1.4885e-01, -1.9782e-02),
    6: (0.0, -6.0999e-02, 1.0273e-01, -3.069e-01, 5.8951e-01, -7.3866e-01, 5.9523e-01, -2.8985e-01, 7.5527e-02, -7.5903e-03),
    7: (0.0, -4.9287e-02, -4.2929e-02, 2.0618e-01, -4.3799e-01, 5.3872e-01, -4.0202e-01, 1.8188e-01, -4.6025e-02, 4.9992e-03),
    8: (0.0, -7.935e-02, 3.2949e-02, -2.8582e-02, 2.527e-02, -2.0349e-02, 1.6118e-02, -7.8664e-03, 1.9073e-03, -1.7946e-04),
    9: (0.0, -5.697e-02, -2.4902e-02, 7.1654e-02, -7.9399e-02, 5.2286e-02, -2.0181e-02, 4.4838e-03, -5.3366e-04, 2.643e-05),
    10: (0.0, -1.9316e-02, -8.8105e-03, 1.0675e-02, -8.0247e-03, 4.3007e-03, -1.3871e-03, 2.5632e-04, -2.529e-05, 1.039e-06),
    11: (0.0, 2.2235e-02, -1.2147e-02, 3.7296e-03, 6.1242e-05, -4.8607e-04, 1.7524e-04, -2.916e-05, 2.3886e-06, -7.756e-08),
    12: (-1.0, -6.505e-02, 1.5356e-02, -5.9185e-03, 3.5846e-03, -1.3916e-03, 2.9996e-04, -3.5469e-05, 2.1668e-06, -5.3673e-08),
    13: (-10.101, -3.7389e-02, 9.9248e-03, -2.1502e-03, 3.6316e-04, -4.7784e-05, 4.4978e-06, -2.7555e-07, 9.7406e-09, -1.4977e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209616B1/embodiment-3")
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
