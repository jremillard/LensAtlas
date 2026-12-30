"""Retrofocus wide-angle lens, 12 elements, 1 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d21
    1: (INF, 0.79702, 2.31321),
    2: (39.1645, 0.7669, 2.343502),
    3: (10.8576, 0.69217, 2.421191),
    4: (3.3949, 0.48909, 2.648358),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5348, -0.022391, 0.010792, 0.007081, -0.04552),
}  # fmt: skip


def rows(d9, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (3.076, 0.1269, 1.796681),  # 1
        (0.7254, 0.7463, None),
        (24.8524, 0.1343, 1.772789),
        (2.617, 0.2239, None),
        (-12.5136, 0.1194, 1.804109),  # 5
        (1.3827, 0.3731, 1.5168),
        (94.947, 0.0075, None),
        (2.1886, 0.3358, 1.79504),
        (-4.1489, d9, None),
        (18.3774, 0.1642, 1.4645),  # 10
        (-2.5065, 0.0075, None),
        (1.3969, 0.3731, 1.4645),
        (-1.2591, 0.1493, 1.796681),
        (5.1811, 0.1493, None),
        (INF, 0.1119, None),  # 15
        (5.2047, 0.3731, 1.796681),
        (1.4335, 0.2985, 1.51823),
        (-1.6205, 0.0075, None),
        (4.0487, 0.0746, 1.80384),
        (0.9718, 0.403, 1.48749),  # 20
        (-2.3739, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805349A/embodiment-6")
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
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
