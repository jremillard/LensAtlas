"""US10962741B2/embodiment-2: miniature camera lens, 6 elements, 3.666 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.666 / 2.1
HALF_FIELD = 38.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.823, 0.215, (1.9229, 18.9)),
    (1.395, 0.035, None),
    (1.471, 0.515, (1.5445, 55.99)),
    (5.487, 0.108, None),  # 5
    (1.873, 0.236, (1.618, 63.33)),
    (2.671, 0.422, None),
    (-3.964, 0.351, (1.5352, 56.09)),
    (-2.365, 0.365, None),
    (-0.888, 0.251, (1.6613, 20.37)),  # 10
    (-1.11, 0.035, None),
    (1.84, 1.028, (1.5352, 56.09)),
    (1.337, 0.828, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.52892, -1.0761e-01, 5.0748e-02, -6.6355e-02, -1.0742e-02, 2.3954e-02, 7.7442e-02, -6.7699e-02),
    3: (-2.396, -1.3369e-01, 1.8162e-01, -9.903e-02, -3.114e-01, 2.1148e-01, 5.6502e-01, -4.9903e-01),
    4: (1.0776, -2.1411e-01, 2.5848e-01, -2.7198e-01, -1.8383e-01, 2.207e-01, 2.7605e-01, -2.8995e-01),
    5: (-160.0, -1.2651e-01, 4.9515e-02, 3.8697e-03, -2.0948e-02, -5.267e-02, -8.2905e-02, 1.998e-01),
    6: (-3.3552, -1.8702e-01, 1.7122e-02, -5.1927e-02, 4.9569e-02, -1.4459e-02, -8.253e-02, 1.2865e-01),
    7: (0.3514, -7.376e-02, -1.3634e-01, 4.0985e-02, 8.6486e-02, -7.8045e-02, -1.0202e-01, 8.6256e-02),
    8: (0.0, -2.0155e-01, 1.7129e-02, -1.0356e-01, -3.9043e-02, 5.2718e-02, 9.6188e-02, -7.1476e-02),
    9: (3.5871, -1.6362e-01, 2.6033e-02, 2.9276e-02, -2.5072e-02, -5.8009e-05, 1.8232e-02, 3.7698e-02),
    10: (-4.923, -8.6414e-02, -1.6205e-02, -1.3619e-02, 1.493e-02, 3.9321e-03, -4.3716e-03, -1.5919e-03),
    11: (-4.0237, -2.9223e-03, -2.9785e-02, 2.7973e-03, 3.4406e-03, 1.2458e-03, 5.479e-04, -5.1227e-04),
    12: (-15.199, -1.0889e-01, 1.9848e-02, 5.0867e-04, -4.6399e-05, -5.0323e-05, -2.0974e-05, 4.5453e-06),
    13: (-6.1904, -4.1797e-02, 8.6632e-03, -1.4061e-03, 9.3555e-05, -1.5771e-06, -2.5172e-07, 1.2901e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10962741B2/embodiment-2")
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
