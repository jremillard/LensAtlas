"""Telephoto lens, 4 elements, 11.78 mm, f/3.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.51324, 0.00085539, 0.00066255, -0.00034726, 8.9916e-05, -1.2021e-05, 0.0, 0.0),
    2: (0.0, -0.011217, 0.0089107, -0.0036657, 0.00061405, -3.8211e-05, 0.0, 0.0),
    4: (21.886, -0.011041, 0.011259, -0.0042634, 0.00052369, 0.0, 0.0, 0.0),
    5: (-1.6527, 0.0010399, 0.0095456, -0.0043894, 0.0057039, -0.0049698, 0.0012793, 0.0),
    6: (0.0, -0.0096162, -0.0037962, 0.011706, -0.0046777, -0.0041428, 0.0035234, -0.0007753),
    7: (0.0, -0.01907, 0.0092483, -0.019858, 0.010736, -0.0039536, 0.00043037, -0.0016124),
    8: (0.0, -0.043915, -0.0073654, -0.0087782, -0.00085338, -0.0031082, 0.0054135, -0.0048377),
    9: (3.4821, -0.010001, 0.00082858, -0.0012825, 0.00058501, 0.00020171, -0.00025552, 6.3565e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.806, 1.499, 1.54),  # 1
    (21.331, 0.14, None),
    (INF, 0.02, None),
    (10.918, 0.864, 1.66),
    (3.823, 0.345, None),  # 5
    (9.732, 1.5, 1.54),
    (5.609, 0.513, None),
    (-3.549, 1.0, 1.66),
    (-3.849, 0.889, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 4.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12044824B2/example-1")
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
