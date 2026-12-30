"""Zoom lens, 10 elements, 28.9587 to 80.5989 mm, f/3.29 to 6.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d7, d14, d17, d21
    1: (INF, 19.6515, 1.664, 1.408, 8.2689, 12.2343),
    2: (INF, 9.7382, 2.048, 1.024, 4.7129, 26.1863),
    3: (INF, 1.28, 2.432, 0.64, 2.432, 52.3914),
    4: (859.102, 19.6515, 1.1767, 1.8953, 8.2689, 12.2343),
    5: (1342.41, 9.7382, 1.5647, 1.5073, 4.7129, 26.1863),
    6: (2423.58, 1.28, 2.0049, 1.0671, 2.432, 52.3914),
    7: (920.075, 19.6515, 1.2085, 1.8635, 8.2689, 12.2343),
    8: (919.451, 9.7382, 1.3445, 1.7275, 4.7129, 26.1863),
    9: (904.05, 1.28, 1.2876, 1.7844, 2.432, 52.3914),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.04756e-06, 1.56802e-07, -2.21107e-09, 2.10253e-11),
}  # fmt: skip


def rows(d4, d7, d14, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-124.449, 1.408, 1.84042),  # 1
        (20.206, 3.712, None),
        (24.4369, 3.84, 1.80458),
        (57.3825, d4, None),
        (28.1052, 5.248, 1.6228),  # 5
        (-25.5686, 1.024, 1.86074),
        (-42.6517, d7, None),
        (INF, 0.0, None),
        (13.9771, 2.944, 1.67025),
        (327.2562, 0.512, None),  # 10
        (-85.7362, 1.024, 1.84042),
        (14.3631, 0.896, None),
        (30.9573, 4.864, 1.60311),
        (-41.5855, d14, None),
        (INF, 2.816, None),  # 15
        (-213.9843, 1.152, 1.77279),
        (39.4519, d17, None),
        (-793.4605, 3.328, 1.61293),
        (-21.9941, 2.56, None),
        (-12.9057, 1.28, 1.77279),  # 20
        (-32.0379, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684639A/embodiment-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
