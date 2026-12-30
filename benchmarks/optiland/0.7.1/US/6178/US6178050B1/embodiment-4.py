"""Zoom lens, 12 elements, 46.088 to 77.2 mm, f/4 to 6.7. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d8, d14, d17, d23
    1: (INF, 7.73, 1.5, 12.66, 19.31),
    2: (INF, 7.73, 1.5, 8.54, 30.08),
    3: (INF, 7.73, 1.5, 1.96, 58.55),
    4: (2356.2, 7.16, 2.06, 12.66, 19.31),
    5: (2349.5, 7.16, 2.07, 8.54, 30.08),
    6: (2327.6, 7.16, 2.07, 1.96, 58.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.907e-07, -4.748e-08, -3.909e-10),
    14: (0.0, 1.638e-05, 9.765e-08, 6.324e-10),
    18: (0.0, -5.118e-06, -8.391e-09, -7e-13),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (99.912, 2.0, 1.6968),  # 1
        (19.343, 5.85, None),
        (514.005, 2.6, 1.48749),
        (-392.456, 0.55, None),
        (44.068, 3.2, 1.61969),  # 5
        (114.615, 8.38, None),
        (19.562, 3.2, 1.67243),
        (24.649, d8, None),
        (28.342, 3.73, 1.51639),
        (-33.857, 1.4, 1.80518),  # 10
        (581.621, 1.0, None),
        (-205.444, 1.2, 1.8091),
        (115.612, 2.68, 1.64627),
        (-30.243, d14, None),
        (268.394, 2.0, 1.51633),  # 15
        (-366.155, 1.5, None),
        (INF, d17, None),
        (-112.079, 4.08, 1.60342),
        (-22.623, 1.07, None),
        (-33.742, 1.6, 1.7725),  # 20
        (-126.855, 4.58, None),
        (-19.239, 2.0, 1.7725),
        (-86.568, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6178050B1/embodiment-4")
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
print(json.dumps(out))
