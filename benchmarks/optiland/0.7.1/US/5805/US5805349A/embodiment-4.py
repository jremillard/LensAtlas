"""Retrofocus wide-angle lens, 9 elements, 1 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d16
    1: (INF, 1.13372, 0.16119, 2.3133),
    2: (39.4722, 1.12045, 0.14792, 2.339838),
    3: (9.4891, 1.08026, 0.10773, 2.420204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6653, -0.081825, -0.019856, -0.0061216, -0.011427),
}  # fmt: skip


def rows(d6, d9, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (10.1795, 0.1269, 1.796681),  # 1
        (0.7688, 0.7463, None),
        (5.5736, 0.1343, 1.772789),
        (2.0069, 0.2353, None),
        (2.1049, 0.4104, 1.79504),  # 5
        (-6.5537, d6, None),
        (1.3145, 0.3511, 1.4645),
        (-1.0293, 0.1088, 1.796681),
        (-9.8784, d9, None),
        (INF, 0.1, None),  # 10
        (7.4363, 0.3723, 1.796681),
        (1.2189, 0.2985, 1.51823),
        (-1.4851, 0.0075, None),
        (3.0371, 0.0746, 1.80384),
        (1.1072, 0.3298, 1.48749),  # 15
        (-2.4042, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805349A/embodiment-4")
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
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
