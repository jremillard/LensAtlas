"""Zoom lens, 7 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d14
    1: (24.4705, 0.0, 38.3706),
    2: (10.4622, 5.0, 42.2165),
    3: (1.1112, 8.0, 50.8108),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (-0.225, 0.0048718, 3.1467e-06, -1.0472e-08, 3.7717e-11, -2.5516e-13),
}  # fmt: skip


def rows(d4, d13, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (91.163, 1.8, 1.64),  # 1
        (16.351, 12.33, None),
        (23.425, 3.0, 1.80458),
        (29.572, d4, None),
        (26.691, 3.0, 1.66755),  # 5
        (-452.851, 3.0, None),
        (21.859, 4.0, 1.72),
        (-335.716, 0.5, None),
        (-47.06, 4.5, 1.86074),
        (18.585, 0.9, None),  # 10
        (68.945, 1.2, 1.84042),
        (21.066, 4.5, 1.59507),
        (-20.536, d13, None),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5381268A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
