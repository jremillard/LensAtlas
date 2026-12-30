"""Zoom lens, 10 elements, 16.27 to 20.02 mm, f/4 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.81  # no value depends on it

POSITIONS = {  # d7, d9, d19
    1: (13.385, 8.476, 37.169682),
    2: (8.992, 9.648, 39.245852),
    3: (4.637, 10.649, 41.813781),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 2.683e-06, -3.696e-08, -4.415e-10),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (34.091, 1.347, 1.713),  # 1
        (16.625, 5.511, None),
        (28.774, 1.391, 1.8042),
        (15.673, 0.224, 1.52972),
        (11.7, 15.045, None),  # 5
        (42.487, 1.942, 1.80518),
        (84.974, d7, None),
        (36.911, 3.187, 1.6727),
        (-222.501, d9, None),
        (INF, 1.36, None),  # 10
        (33.153, 3.062, 1.497),
        (-17.822, 1.2, 1.8061),
        (-434.082, 4.0, None),
        (-474.184, 1.501, 1.7552),
        (30.429, 0.55, None),  # 15
        (80.069, 2.926, 1.48749),
        (-22.48, 0.0, None),
        (147.854, 2.043, 1.48749),
        (-32.0, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223437B2/embodiment-7")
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
