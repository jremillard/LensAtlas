"""Zoom lens, 21 elements, 30 to 150 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 27
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d21, d26
    1: (1.5, 38.25, 20.0),
    2: (32.58, 25.71, 1.47),
    3: (44.16, 1.5, 14.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (6475.21, 7.28288e-07, 1.43818e-09, -1.89454e-11, -7.91776e-14, 9.52326e-16),
}  # fmt: skip


def rows(d14, d21, d26):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (295.01268, 2.66, 1.772499),  # 1
        (57.20621, 16.51744, None),
        (-126.03429, 2.375, 1.58913),
        (-752.89141, 1.04955, None),
        (92.29299, 4.75, 1.92286),  # 5
        (155.58877, 3.80686, None),
        (344.35398, 2.28, 1.805181),
        (126.07007, 14.08461, 1.58913),
        (-116.07149, 18.59321, None),
        (99.01089, 2.185, 1.805181),  # 10
        (55.58844, 16.67748, 1.496999),
        (-195.44112, 0.19, None),
        (66.75712, 8.88535, 1.59522),
        (752.8962, d14, None),
        (98.72346, 1.235, 1.816),  # 15
        (30.28261, 4.84874, None),
        (-55.04852, 1.14, 1.58913),
        (29.02742, 4.45572, 1.808095),
        (683.54291, 1.82601, None),
        (-43.07889, 1.235, 1.772499),  # 20
        (1337.7363, d21, None),
        (66.18922, 1.235, 1.834),
        (34.65998, 3.06641, 1.48749),
        (-157.47489, 0.19, None),
        (90.68628, 1.90796, 1.58913),  # 25
        (-244.91474, d26, None),
        (INF, 1.49938, None),
        (31.00767, 1.425, 1.755199),
        (19.78262, 3.46411, 1.59201),
        (83.92386, 14.71759, None),  # 30
        (48.39285, 3.81455, 1.761821),
        (-23.3822, 1.2, 1.749505),
        (24.14287, 15.00026, None),
        (37.69649, 7.47218, 1.496999),
        (-31.38922, 4.19375, None),  # 35
        (-28.03877, 1.2, 1.90366),
        (-56.90913, 46.04769, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8928991B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
