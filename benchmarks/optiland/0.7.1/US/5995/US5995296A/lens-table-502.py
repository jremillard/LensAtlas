"""Zoom lens, 22 elements, 10 to 350 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 22
EPD = 0.5  # no value depends on it

POSITIONS = {  # d10, d18, d21, d42
    1: (3.61, 114.92, 4.0, 8.576834),
    2: (53.65, 59.4, 9.49, 8.573628),
    3: (84.12, 24.16, 14.26, 8.571471),
    4: (104.93, 5.99, 11.61, 8.593429),
    5: (111.04, 10.57, 0.92, 8.624414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 5.469e-06, -1.477e-08, 6.491e-11, -1.311e-13),
    16: (-3.451, 8.108e-06, 1.963e-08, -9.43e-11, 3.744e-13),
}  # fmt: skip


def rows(d10, d18, d21, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (-1551.086, 2.5, 1.72311),  # 1
        (243.004, 4.84, None),
        (817.493, 7.29, 1.43985),
        (-351.281, 10.48, None),
        (204.382, 10.64, 1.43985),  # 5
        (-547.737, 0.25, None),
        (141.755, 8.38, 1.49845),
        (626.139, 0.25, None),
        (107.15, 8.04, 1.48915),
        (256.888, d10, None),  # 10
        (INF, 1.0, 1.82017),
        (19.187, 6.87, None),
        (-81.049, 6.58, 1.81264),
        (-17.529, 1.0, 1.82017),
        (-442.122, 0.25, None),  # 15
        (52.972, 7.73, 1.57047),
        (-22.794, 1.0, 1.88815),
        (-142.437, d18, None),
        (-43.748, 1.0, 1.80401),
        (60.119, 3.73, 1.93306),  # 20
        (2127.464, d21, None),
        (INF, 1.3, None),
        (-10071.957, 5.02, 1.62286),
        (-52.527, 0.2, None),
        (140.974, 3.91, 1.52033),  # 25
        (-157.806, 0.2, None),
        (43.266, 9.3, 1.48915),
        (-63.465, 1.5, 1.83932),
        (112.736, 42.5, None),
        (120.958, 5.87, 1.52033),  # 30
        (-67.714, 0.62, None),
        (108.334, 1.5, 1.80401),
        (32.388, 6.72, 1.52032),
        (1263.816, 0.82, None),
        (31.886, 8.03, 1.48915),  # 35
        (-60.905, 1.5, 1.79012),
        (123.142, 2.41, None),
        (-1081.305, 1.72, 1.52033),
        (469.337, 5.5, None),
        (INF, 37.5, 1.60718),  # 40
        (INF, 20.25, 1.51825),
        (INF, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5995296A/lens-table-502")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
