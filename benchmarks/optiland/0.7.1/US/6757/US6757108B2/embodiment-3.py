"""Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9. Optiland 0.7.1.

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

POSITIONS = {  # d8, d16
    1: (33.02, 44.41562),
    2: (17.83, 55.07129),
    3: (1.2, 86.04323),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.0293e-05, -2.1736e-08, 6.5859e-11, -3.5672e-13, 3.3528e-16),
}  # fmt: skip


def rows(d8, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (50.042, 1.2, 1.70154),  # 1
        (21.212, 5.93, None),
        (65.233, 1.0, 1.6485),
        (21.292, 4.68, None),
        (32.593, 3.77, 1.78472),  # 5
        (74.551, 0.1, None),
        (65.153, 2.1, 1.52538),
        (65.239, d8, None),
        (33.142, 2.77, 1.61272),
        (-2864.281, 0.1, None),  # 10
        (20.57, 3.12, 1.61405),
        (70.039, 3.05, None),
        (-176.367, 6.69, 1.71736),
        (15.933, 0.84, None),
        (27.987, 4.74, 1.51742),  # 15
        (-37.532, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6757108B2/embodiment-3")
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
