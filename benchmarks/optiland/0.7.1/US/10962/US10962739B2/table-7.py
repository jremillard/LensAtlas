"""Wide-angle lens, 4 elements, 2.15 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.1233, 0.036012, -0.0077363, 0.011687, -0.0089687, 0.0024306, 0.0005413, -0.00023742),
    2: (5.0, 0.083804, -0.033726, -0.027503, 0.052194, -0.01883, -0.0037102, 0.0021635),
    4: (-99.0, -0.15516, -0.043653, -0.59461, 0.96216, 1.41e-12, 8.2685e-13, -2.2703e-14),
    5: (-0.438, -0.22284, 0.18191, 0.029004, -0.16856, 0.098037, 6.2261e-10, 1.3983e-10),
    6: (-1.1023, 0.073373, 0.00038029, 0.18771, -0.055472, -0.014583, -0.022173, 0.0062736),
    7: (-1.1434, -0.0056954, 0.083664, -0.066584, 0.040734, -0.0058777, -0.0041634, 0.00053386),
    8: (-0.7406, -0.21638, 0.042039, -0.01004, 0.00099142, 8.337e-05, 9.2506e-06, -5.1068e-06),
    9: (-0.8801, -0.17237, 0.034721, -0.0047304, 7.4963e-05, 6.0811e-06, 3.4355e-06, -2.3461e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.2073, 0.5487, 1.64),  # 1
    (16.2914, 0.4313, None),
    (INF, 0.2001, None),
    (-13.9694, 0.986, 1.55),
    (-1.00877, 0.2116, None),  # 5
    (-0.5252, 0.3459, 1.64),
    (-0.7344, 0.03, None),
    (1.1793, 0.6775, 1.55),
    (1.1165, 0.6817, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10962739B2/table-7")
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
