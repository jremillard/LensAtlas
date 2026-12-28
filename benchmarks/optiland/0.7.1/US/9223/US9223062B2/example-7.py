"""US9223062B2/example-7: miniature camera lens, 4 elements, 2.86 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.07
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.131, None),  # 1: stop
    (1.597, 0.71, (1.5346, 56.16)),
    (-5.46, 0.117, None),
    (-2.317, 0.269, (1.6349, 23.97)),
    (-9.455, 0.518, None),  # 5
    (-1.603, 0.438, (1.5346, 56.16)),
    (-0.726, 0.142, None),
    (2.955, 0.487, (1.5346, 56.16)),
    (0.782, 0.4, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.516, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2488, -5.414e-02, 3.12e-01, -1.361e+00, 2.458e+00, -1.8e+00, -4.257e-01, 0.0),
    3: (0.0, -8.851e-02, -5.988e-01, 5.808e-01, -5.448e-01, 6.002e-01, -4.325e-01, 0.0),
    4: (0.0, 2.045e-02, -7.666e-01, 1.185e-01, 1.614e+00, -1.839e+00, 7.157e-01, 0.0),
    5: (48.35, 1.762e-01, -5.149e-01, 5.674e-01, -4.777e-01, 2.216e-01, -8.974e-02, 0.0),
    6: (0.0, 1.254e-01, -1.776e-03, -4.772e-01, 2.991e-01, 4.785e-01, -7.615e-01, 0.0),
    7: (-0.5893, 5.572e-01, -6.129e-01, 7.701e-01, -3.874e-01, -5.62e-02, 1.63e-01, 0.0),
    8: (0.0, -2.179e-01, 9.278e-02, -1.034e-02, -2.491e-03, 2.77e-04, 1.35e-04, -2.04e-05),
    9: (-5.258, -1.142e-01, 5.84e-02, -2.223e-02, 4.483e-03, -1.957e-04, -7.575e-05, 8.708e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223062B2/example-7")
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
