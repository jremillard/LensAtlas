"""US11668897B2/example-3: miniature camera lens, 5 elements, 7.21 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.21 / 2.4
HALF_FIELD = 14.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8276, None),  # 1: stop
    (1.5674, 1.1966, (1.544, 55.93)),
    (-26.4128, 0.1811, None),
    (9.1794, 0.23, (1.671, 19.24)),
    (2.3459, 0.3935, None),  # 5
    (INF, 0.0776, None),
    (-14.0053, 0.2578, (1.544, 55.93)),
    (3.6143, 1.7823, None),
    (-4.2089, 0.6018, (1.671, 19.24)),
    (-2.0295, 0.0534, None),  # 10
    (-1.6349, 0.39, (1.544, 55.93)),
    (-3.2593, 0.3, None),
    (INF, 0.11, (1.517, 64.17)),
    (INF, 0.4257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.3457682, -2.424729e-03, 4.441366e-02, -8.89479e-02, 1.044394e-01, -6.800165e-02, 2.294748e-02, -3.124037e-03),
    3: (1.138584, -3.269026e-02, 7.47158e-02, -5.254751e-02, -6.289692e-03, 3.391525e-02, -1.913125e-02, 3.417252e-03),
    4: (62.04916, -1.479395e-01, 3.004874e-01, -7.747315e-02, -3.735328e-01, 5.8702e-01, -3.579566e-01, 7.734337e-02),
    5: (-37.5177, 2.495935e-01, -3.450946e-01, 1.333171e+00, -1.836224e+00, 1.278514e+00, 0.0, 0.0),
    7: (-69.43341, 2.30082e-01, -6.454443e-01, 3.384087e+00, -1.00032e+01, 1.705452e+01, -1.528295e+01, 5.60439e+00),
    8: (8.880131, 2.127847e-01, -1.238251e-01, 4.675215e-01, -1.909197e+00, 4.181211e+00, -4.640212e+00, 2.060422e+00),
    9: (-24.64807, -6.632187e-02, 6.736174e-02, -4.556941e-02, 6.46159e-04, 8.889459e-03, -2.497369e-03, 1.508e-04),
    10: (-1.456021, -7.445058e-02, 1.391439e-01, -1.224123e-01, 5.134551e-02, -1.217252e-02, 2.052155e-03, -2.038227e-04),
    11: (-1.675785, -2.538797e-02, 6.850965e-02, -6.222485e-02, 3.621415e-02, -1.192001e-02, 2.060674e-03, -1.478328e-04),
    12: (0.5702291, 3.086805e-02, -6.564286e-02, 5.470544e-02, -1.889906e-02, 2.361557e-03, 9.327246e-05, -3.120806e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11668897B2/example-3")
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
