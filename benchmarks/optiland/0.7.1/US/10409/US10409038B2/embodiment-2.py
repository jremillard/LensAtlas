"""US10409038B2/embodiment-2: miniature camera lens, 6 elements, 3.8 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.8 / 2.1
HALF_FIELD = 38.205

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.401, 0.24, (1.6355, 23.97)),
    (1.706, 0.049, None),
    (1.819, 0.556, (1.5445, 55.99)),
    (-14.761, 0.729, None),  # 5
    (25.177, 0.377, (1.6613, 20.37)),
    (3.953, 0.253, None),
    (-2.6, 0.434, (1.8208, 42.71)),
    (-1.781, 0.03, None),
    (4.634, 0.338, (1.7738, 47.17)),  # 10
    (34.045, 1.032, None),
    (-2.185, 0.24, (1.5352, 56.09)),
    (12.501, 0.112, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.112, 4.2423e-04, -3.4291e-02, -3.9266e-02, 5.6277e-02, 3.4915e-02, -1.0343e-01, 5.1851e-02),
    3: (-5.8833, -2.9487e-03, -1.9142e-02, -5.6773e-02, 9.4631e-02, -4.5874e-02, -1.0252e-02, 1.3962e-02),
    4: (-5.1481, 4.6521e-02, 1.1143e-02, -3.3151e-02, 3.8427e-02, -7.3822e-03, -1.0748e-02, 4.1129e-03),
    5: (0.0, -3.247e-02, 5.0506e-03, 2.2172e-02, -3.6509e-02, 3.3685e-02, -1.8385e-02, 2.5887e-03),
    6: (0.0, -1.9224e-01, -2.8431e-03, 6.6901e-02, -8.0933e-02, -2.8726e-03, 6.6754e-02, -3.3589e-02),
    7: (0.0, -1.62e-01, 4.7436e-02, -1.4489e-02, 2.4191e-03, 1.8638e-03, -1.6234e-03, 5.2755e-04),
    8: (1.894, 5.0916e-02, -1.612e-02, 1.4258e-02, 5.5988e-04, -1.7527e-03, -1.1199e-04, 3.3715e-04),
    9: (-3.5117, -5.2682e-02, 8.0633e-03, 7.3017e-03, -6.5393e-04, -1.373e-04, 2.001e-04, -5.3397e-05),
    10: (0.0, -1.7806e-02, 2.1962e-03, -1.0211e-04, -1.1457e-04, 2.3809e-06, 9.1189e-06, -2.6874e-06),
    11: (0.0, -1.3647e-03, 2.2501e-03, 4.2101e-04, -9.1673e-05, -3.6479e-05, -1.7509e-06, 1.1205e-06),
    12: (-2.7248, -2.9458e-02, 6.3532e-03, 6.5019e-04, -8.4784e-05, -1.232e-05, -1.2189e-06, 4.0417e-07),
    13: (9.1565, -2.247e-02, 2.2797e-03, -2.304e-05, -1.2988e-05, -3.5609e-06, 5.1836e-08, 5.122e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409038B2/embodiment-2")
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
