"""Miniature camera lens, 6 elements, 4.3429 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.47056, 0.0048633, 0.020019, -0.013072, -0.0017521, 0.0051796, 0.000518, -0.0014941),
    2: (-9335.2, 0.016985, -0.003931, 0.007404, -0.015839, -0.0028569, 0.013301, -0.0054005),
    4: (46.031, 0.00017888, 0.0067971, 0.017546, -0.039179, 0.0042183, 0.038115, -0.019859),
    5: (-1.1777, -0.0030121, 0.0022202, 0.029544, -0.010539, -0.028319, -0.0014444, 0.030968),
    6: (19.617, 0.023507, -0.048752, -0.020138, 0.049782, 0.0087619, -0.067853, 0.061009),
    7: (23.766, 0.013491, -0.028882, 0.008247, 0.015004, 0.004226, 0.0010177, 0.0033452),
    8: (0.0, -0.086507, 0.014384, 0.001199, -0.00014989, 0.0032687, 0.0016135, -0.0010527),
    9: (0.0, -0.072602, -0.016662, 0.0022984, 0.001218, -0.001302, -0.00067333, 0.00095399),
    10: (4.7146, -0.024232, -0.025013, 0.010532, -0.0068189, -0.0010264, 0.00060671, 0.00026263),
    11: (-4.099, -0.061458, 0.02616, -0.0018396, 0.00081068, -0.00029452, -5.7128e-05, 1.5833e-05),
    12: (0.0, -0.01458, 0.0085162, 4.8507e-05, -9.3934e-05, -4.7417e-06, 5.4131e-07, 8.0377e-08),
    13: (-22.076, -0.042257, 0.0089152, -0.0016895, 0.00011587, 3.1438e-06, -5.8328e-09, -5.4126e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.71056, 0.79, 1.5441),  # 1
    (-50.86334, 0.03, None),
    (INF, 0.015, None),
    (12.47239, 0.225, 1.651),
    (2.95117, 0.42, None),  # 5
    (-5.00427, 0.225, 1.651),
    (-5.87825, 0.05, None),
    (12.08679, 0.465, 1.5441),
    (62.44572, 0.44, None),
    (-4.65373, 0.52, 1.5441),  # 10
    (-1.23157, 0.42, None),
    (-2.86555, 0.32, 1.5441),
    (2.14699, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.44, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9618725B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
