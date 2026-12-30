"""Miniature camera lens, 6 elements, 3.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.002362, 7.1e-05, 0.0),
    2: (-0.070237, -2.7e-05, -0.000937, 0.0),
    3: (-1.91777, 0.000235, -8.9e-05, 0.000274),
    4: (0.92986, 0.006087, 0.001455, 0.000122),
    8: (-54.81723, -0.00522, 0.000173, -8e-06),
    9: (22.549235, -0.027239, 0.002578, -0.000153),
    10: (6.951181, -0.009539, 0.000136, 0.0),
    11: (-25.81716, 0.007946, -0.001059, 4.2e-05),
    12: (-8.669333, -0.001414, 0.000379, -1.4e-05),
    13: (-24.61728, -0.005844, 0.00017, 2e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.895, 0.469, 1.5348),  # 1
    (1.803, 1.641, None),
    (20.0, 1.0, 1.6612),
    (100.599, 0.16, None),
    (INF, 0.1, None),  # 5
    (-13.344, 2.05, 1.755),
    (-3.323, 0.1, None),
    (12.068, 1.108, 1.5348),
    (-21.107, 0.63, None),
    (-12.915, 0.445, 1.6612),  # 10
    (5.266, 0.1, None),
    (3.565, 1.623, 1.5348),
    (-7.933, 0.5, None),
    (INF, 0.4, 1.5168),
    (INF, 0.1, None),  # 15
    (INF, 0.4, 1.5168),
    (INF, 3.193, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11686920B2/table-14")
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
