"""Zoom lens, 12 elements, 67.95 to 35.93 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d23
    1: (1.0, 16.62, 3.3, 58.352086),
    2: (13.2, 10.01, 9.91, 52.505002),
    3: (37.12, 3.4, 16.52, 46.659447),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, -4.56e-07, 1.01e-06, -1.38e-08, -5.44e-09, 5.6e-10, -1.68e-11, -4.24e-15, 5.64e-15),
}  # fmt: skip


def rows(d6, d13, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (71.545, 2.2, 1.7725),  # 1
        (36.661, 14.68, None),
        (-120.365, 1.8, 1.883),
        (54.024, 1.7, None),
        (60.717, 3.97, 1.84666),  # 5
        (-6989.016, d6, None),
        (90.513, 1.5, 1.84666),
        (35.995, 6.13, 1.6968),
        (-117.445, 0.15, None),
        (58.981, 3.08, 1.7725),  # 10
        (115.128, 0.15, None),
        (49.513, 4.48, 1.6968),
        (1229.061, d13, None),
        (-110.357, 3.37, 1.78472),
        (-34.261, 1.3, 1.65844),  # 15
        (60.882, 2.87, None),
        (INF, d17, None),
        (-129.95, 1.3, 1.84666),
        (42.128, 2.33, None),
        (-123.711, 2.27, 1.6968),  # 20
        (-52.154, 0.15, None),
        (62.882, 4.63, 1.7725),
        (-62.882, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000550A/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
