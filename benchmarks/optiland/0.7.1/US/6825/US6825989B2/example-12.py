"""Zoom lens, 16 elements, 7.353 to 74.688 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.36006, 52.40573, 17.47445, 1.5, 6.18879, 1.19155),
    2: (12.88245, 25.29926, 12.09215, 3.82243, 6.989, 7.72421),
    3: (31.00495, 11.47801, 9.07829, 6.29079, 5.58223, 5.356),
    4: (49.05687, 5.29211, 6.89688, 8.7222, 5.3426, 9.5272),
    5: (59.99418, 1.70314, 1.02608, 16.22424, 5.88322, 3.221),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.1955e-06, 7.9776e-10, 4.2465e-12),
    18: (0.0, -2.2173e-05, -5.2442e-10, -1.3172e-10),
    27: (0.0, -4.3385e-06, -5.8507e-09, -3.8312e-10),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (82.2399, 2.6, 1.84666),  # 1
        (60.0259, 0.1, None),
        (60.6829, 7.75, 1.497),
        (307.4605, 0.2, None),
        (72.7643, 5.85, 1.60311),  # 5
        (328.6935, d6, None),
        (266.6699, 1.8, 1.816),
        (18.3068, 6.0269, None),
        (-91.9091, 1.1, 1.734),
        (31.9296, 5.1735, None),  # 10
        (-33.4696, 1.2, 1.713),
        (13870.0, 0.15, None),
        (76.1645, 6.2143, 1.69895),
        (-29.0944, d14, None),
        (-256.8086, 1.0, 1.78472),  # 15
        (217.761, 0.203, None),
        (INF, d17, None),
        (19.341, 5.5508, 1.497),
        (-61.9647, 0.1774, None),
        (28.8671, 1.141, 1.8044),  # 20
        (13.5945, 5.8, 1.497),
        (5392.6719, d22, None),
        (-154.678, 0.9, 1.51633),
        (11.7076, 3.6031, 1.84666),
        (15.0847, d25, None),  # 25
        (50.4757, 3.2775, 1.497),
        (-50.8313, 0.15, None),
        (45.8348, 5.5505, 1.60311),
        (-13.2011, 0.85, 1.84666),
        (-38.4178, d30, None),  # 30
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 35
        (INF, 1.24, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825989B2/example-12")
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
