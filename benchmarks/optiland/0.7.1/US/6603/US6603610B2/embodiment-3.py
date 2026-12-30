"""Zoom lens, 9 elements, 30.88 to 30.9 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d17
    1: (INF, 6.69, 37.33),
    2: (1536.11, 6.49, 37.95),
    3: (199.24, 5.16, 41.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 2.06e-05, 3.649e-08, -5.445e-11),
}  # fmt: skip


def rows(d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (68.996, 5.35, 1.72916),  # 1
        (1151.913, 0.15, None),
        (249.758, 1.67, 1.64769),
        (24.275, 4.19, None),
        (72.171, 1.2, 1.618),  # 5
        (21.571, 8.8, None),
        (35.383, 5.0, 1.801),
        (-241.619, d8, None),
        (-52.258, 1.7, 1.53172),
        (18.699, 8.56, 1.804),  # 10
        (-57.906, 0.7, None),
        (INF, 6.64, None),
        (-20.551, 1.5, 1.84666),
        (54.517, 4.16, 1.7275),
        (-44.919, 0.1, None),  # 15
        (-302.291, 4.36, 1.7725),
        (-23.318, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6603610B2/embodiment-3")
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
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
