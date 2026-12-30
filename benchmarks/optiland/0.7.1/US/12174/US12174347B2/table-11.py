"""Miniature camera lens, 6 elements, 3.06 mm, f/1.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-3.0339, 0.06261, 3.5361, -70.478, 897.14, -7714.6, 46417.0, -199760.0, 621830.0, -1401500.0),
    2: (8.5303, -0.029116, -0.13942, 1.2279, -7.1182, -96.989, 2173.1, -19656.0, 106480.0, -378220.0),
    3: (90.0, -0.15697, 1.6159, -26.165, 252.67, -1607.4, 6886.3, -19977.0, 38654.0, -47738.0),
    4: (0.0, 0.23541, -3.8577, -5.603, 415.87, -4572.0, 28768.0, -119200.0, 338950.0, -666410.0),
    5: (0.0, 0.40778, -3.6824, -13.804, 390.94, -3338.5, 16742.0, -53751.0, 108340.0, -115080.0),
    6: (-85.977, 0.4602, -3.7691, 17.409, -58.883, 122.22, -55.255, -538.88, 1926.6, -3465.9),
    7: (89.3375, 0.014418, -2.5714, 14.221, -56.922, 176.98, -430.54, 814.76, -1190.5, 1316.3),
    8: (0.0, -0.18378, -0.97108, 4.2291, -8.5582, 0.41318, 51.665, -164.9, 288.2, -325.59),
    9: (0.0, 0.0050631, -0.63132, 1.7067, -2.3827, -2.0379, 19.802, -48.791, 68.081, -60.141),
    10: (-1.0, 0.25563, -0.45001, 0.94334, -3.8611, 14.487, -35.99, 59.386, -66.86, 52.194),
    11: (-92.7013, -0.25196, 0.27646, -0.18234, 0.036157, 0.023612, -0.00011117, -0.02439, 0.021443, -0.0096246),
    12: (-4.5518, -0.24201, 0.35708, -0.41166, 0.35161, -0.22244, 0.10433, -0.036336, 0.0093913, -0.0017907),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3611, 0.4011, 1.55),  # 1
    (2.8702, 0.2879, None),
    (-49.1841, 0.3557, 1.55),
    (-4.087, 0.0401, None),
    (-7.0391, 0.215, 1.68),  # 5
    (-12.4892, 0.1236, None),
    (-30.3789, 0.218, 1.67),
    (5.7357, 0.1935, None),
    (-3.1522, 0.7267, 1.55),
    (-0.7812, 0.1817, None),  # 10
    (3.3969, 0.415, 1.54),
    (0.7275, 0.6753, None),
    (INF, 0.11, 1.52),
    (INF, 0.3163, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12174347B2/table-11")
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
