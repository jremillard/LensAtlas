"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.49  # no value depends on it

POSITIONS = {  # object distance, d8, d17, d21
    1: (544.12, 11.286, 3.382, 0.43984),
    2: (648.34, 11.313, 3.355, 0.44021),
    3: (778.71, 11.336, 3.332, 0.4401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (4.024, 5.403579e-06, -7.515931e-09, 4.387823e-12, 3.086128e-15, -4.918884e-18, 1.752408e-21),
    2: (-0.53171, 3.328325e-06, 1.202511e-08, -8.461645e-11, 7.278228e-14, 2.596786e-16, -4.23094e-19),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (103.1989, 4.5, 1.491738),  # 1
        (18.84932, 23.63, None),
        (-60.368, 2.2, 1.744),
        (36.41, 14.89, None),
        (118.802, 8.41, 1.74949),  # 5
        (-57.29, 20.02, None),
        (INF, 38.56, None),
        (INF, d8, None),
        (54.12, 6.97, 1.496998),
        (-24.896, 2.97, 1.7725),  # 10
        (-47.77, 17.99, None),
        (55.935, 1.98, 1.84666),
        (28.708, 1.87, None),
        (32.324, 5.92, 1.496998),
        (-93.672, 0.94, None),  # 15
        (37.005, 4.69, 1.48749),
        (-599.472, d17, None),
        (INF, 24.0, 1.516328),
        (INF, 4.0, None),
        (INF, 3.0, 1.48749),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-8")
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
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
