"""Miniature camera lens, 7 elements, 4.7 mm, f/1.808. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.8127, 0.0142, 0.0092, -0.0157, 0.0206, -0.0137, 0.0037, 0.0003, -0.0003, 0.0),
    2: (5.6538, -0.0472, 0.0448, -0.0321, 0.0158, -0.0059, 0.001, 0.0004, -0.0002, 0.0),
    3: (-10.668, -0.0824, 0.0792, -0.0266, -0.0158, 0.0274, -0.0153, 0.0039, -0.0004, 0.0),
    4: (-0.1737, -0.0508, 0.0303, 0.1129, -0.3063, 0.4131, -0.3101, 0.1243, -0.0205, 0.0),
    5: (0.0, -0.0377, 0.0156, -0.0597, 0.0773, -0.0624, 0.0268, -0.0045, 3e-05, 0.0),
    6: (0.0, -0.0706, 0.0482, -0.0575, -0.0009, 0.0419, -0.0392, 0.0166, -0.0028, 0.0),
    7: (46.114, -0.1374, 0.0451, 0.0051, -0.0298, 0.0052, 0.0076, -0.0027, 0.0001, 0.0),
    8: (99.0, -0.1096, -0.0451, 0.1394, -0.1519, 0.0948, -0.0333, 0.006, -0.0004, 0.0),
    9: (-99.0, -0.0865, 0.1152, -0.1605, 0.1182, -0.0466, 0.0099, -0.0011, 5e-05, 0.0),
    10: (-0.2245, 0.0593, -0.0542, 0.0004, 0.0119, -0.0044, 0.0007, -5e-05, 1e-06, 0.0),
    11: (-99.0, 0.1031, -0.1094, 0.0579, -0.0216, 0.005, -0.0007, 4e-05, -1e-06, 0.0),
    12: (-4.7232, 0.1521, -0.1221, 0.0592, -0.0202, 0.0046, -0.0007, 5e-05, -2e-06, 0.0),
    13: (-1.1986, -0.0323, -0.0724, 0.0507, -0.0141, 0.0021, -0.0002, 8e-06, -2e-07, 0.0),
    14: (-1.2644, -0.1675, 0.0662, -0.0204, 0.0047, -0.0007, 8e-05, -5e-06, 2e-07, -2e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.9548, 0.7678, 1.544),  # 1
    (7.8859, 0.1005, None),
    (4.8288, 0.2366, 1.661),
    (2.8662, 0.4493, None),
    (8.8655, 0.4845, 1.544),  # 5
    (16.6746, 0.2752, None),
    (10.6715, 0.3698, 1.544),
    (22.4472, 0.2801, None),
    (-4.3816, 0.2711, 1.661),
    (-4.3828, 0.105, None),  # 10
    (7.9522, 0.5677, 1.544),
    (-3.0368, 0.4648, None),
    (-7.5079, 0.32, 1.544),
    (1.7962, 0.1891, None),
    (INF, 0.11, None),  # 15
    (INF, 0.6749, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12210215B2/table-21")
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
