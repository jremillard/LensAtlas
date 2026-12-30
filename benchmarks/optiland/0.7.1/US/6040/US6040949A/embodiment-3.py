"""Zoom lens, 4 elements, 2.901 to 5.903 mm, f/2.9 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (15.468, 1.9525, 2.512847),
    2: (10.072, 7.8448, 2.016132),
    3: (8.3036, 9.1097, 2.519671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (41.42987, 0.00048703, 2.5363e-05, -3.0906e-07, 4.543e-10),
    3: (-5.93953, 8.2217e-05, 7.7353e-05, -6.5852e-06, 1.8539e-07),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (38.795, 1.2, 1.49023),  # 1
        (3.3527, d2, None),
        (9.5827, 2.7187, 1.49023),
        (-8.875, d4, None),
        (7.1408, 3.0, 1.62299),  # 5
        (-5.2573, 0.9375, 1.84667),
        (-224.732, 2.0, None),
        (INF, 0.55, 1.51633),
        (INF, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6040949A/embodiment-3")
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
