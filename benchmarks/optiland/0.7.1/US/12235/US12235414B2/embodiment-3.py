"""US12235414B2/embodiment-3: miniature camera lens, 5 elements, 7.406 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.406 / 1.66
HALF_FIELD = 15.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.236, None),  # 1: stop
    (2.334, 2.204, (1.5444, 55.82)),
    (-3.755, 0.05, None),
    (-13.496, 0.342, (1.6701, 19.39)),
    (4.9, 0.288, None),  # 5
    (5.873, 0.239, (1.5444, 55.82)),
    (1.96, 1.617, None),
    (141.583, 0.43, (1.6701, 19.39)),
    (-9.44, 0.276, None),
    (-2.423, 0.39, (1.5444, 55.82)),  # 10
    (-3.091, 0.337, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.37893, 1.0377e-03, 1.4941e-03, -1.8254e-03, 1.5251e-03, -7.9736e-04, 2.5821e-04, -4.9866e-05, 5.1374e-06, -2.1858e-07),
    3: (1.5996, 3.2717e-02, 8.5769e-04, 1.7945e-03, -3.9458e-03, 2.352e-03, -7.4552e-04, 1.3979e-04, -1.4743e-05, 6.8107e-07),
    4: (-8.3689, -2.5012e-02, 1.6657e-02, 1.7814e-02, -2.3114e-02, 1.3435e-02, -4.7863e-03, 1.0769e-03, -1.3931e-04, 7.8189e-06),
    5: (5.0582, -3.2833e-03, -2.475e-02, 4.2256e-02, -1.8405e-02, 1.8152e-02, -1.6126e-02, 7.1858e-03, -9.4909e-04, -4.1508e-05),
    6: (-6.3544, 1.4833e-01, -2.2353e-01, 3.0001e-01, -3.5223e-01, 3.7083e-01, -2.7079e-01, 1.2366e-01, -3.1872e-02, 3.4962e-03),
    7: (-14.885, 3.407e-01, -4.7835e-01, 7.0245e-01, -8.6278e-01, 8.528e-01, -5.839e-01, 2.5043e-01, -5.6904e-02, 4.1948e-03),
    8: (-1000.0, -5.8601e-02, -4.563e-02, 1.3107e-01, -2.7243e-01, 3.2301e-01, -2.3229e-01, 9.7579e-02, -2.1637e-02, 1.9569e-03),
    9: (20.622, -8.6679e-02, 2.8216e-02, -1.2298e-02, -6.7508e-03, 1.5063e-02, -1.2426e-02, 4.7316e-03, -7.4194e-04, 3.3548e-05),
    10: (-17.383, -1.933e-01, 2.0462e-01, -1.3165e-01, 7.9023e-02, -4.6753e-02, 1.9719e-02, -4.9704e-03, 6.7623e-04, -3.8571e-05),
    11: (-26.143, -1.1534e-01, 8.2569e-02, -4.2463e-03, -4.2197e-02, 3.7537e-02, -1.696e-02, 4.3909e-03, -6.1688e-04, 3.6728e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12235414B2/embodiment-3")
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
