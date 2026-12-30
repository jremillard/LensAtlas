"""Zoom lens, 8 elements, 39.14 to 111.559 mm, f/4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16
    1: (0.874, 4.217, 20.113, 7.0),
    2: (13.039, 2.752, 9.412, 29.331),
    3: (20.485, 2.905, 1.812, 65.717),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-5.208, -0.0001485, -7.886e-07, 3.378e-09, -2.042e-10),
    13: (-1.165, 3.401e-06, 2.266e-08, -2.116e-10, 4.777e-13),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (28.795, 1.1, 1.66106),  # 1
        (20.301, 1.5, None),
        (19.175, 2.908, 1.56883),
        (55.532, d4, None),
        (40.205, 0.8, 1.83999),  # 5
        (8.718, 3.705, 1.81512),
        (36.141, d7, None),
        (INF, 2.111, None),
        (-24.986, 3.433, 1.79617),
        (62.699, 0.1, None),  # 10
        (43.62, 6.88, 1.69453),
        (-13.541, d12, None),
        (-29.448, 3.417, 1.84666),
        (-20.203, 1.124, None),
        (-18.035, 1.5, 1.6968),  # 15
        (175.409, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687401A/table-4")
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
