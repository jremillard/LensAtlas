"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.9 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (0.83, 22.1, 13.68, 0.8, 5.67),
    2: (12.82, 10.1, 9.87, 4.61, 5.67),
    3: (21.03, 1.9, 12.78, 1.7, 5.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.0, -1.0975e-05, 7.4001e-07, 0.0),
    16: (-1.0, -5.8875e-05, 1.1028e-07, -5.7869e-09),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (46.829, 1.4, 1.84666),  # 1
        (27.662, 5.57, 1.497),
        (-174.104, 0.1, None),
        (25.347, 3.72, 1.72916),
        (79.191, d5, None),  # 5
        (34.822, 0.9, 1.883),
        (7.429, 2.81, None),
        (-12.854, 3.39, 1.84666),
        (-5.73, 0.9, 1.883),
        (45.452, 0.34, None),  # 10
        (23.938, 1.87, 1.64769),
        (-41.572, d12, None),
        (13.5, 2.31, 1.497),
        (-14.03, 0.9, 1.61293),
        (-106.309, d15, None),  # 15
        (15.792, 2.22, 1.58913),
        (-38.529, 5.88, None),
        (15.674, 0.9, 1.84666),
        (6.512, 2.32, 1.51742),
        (27.209, d20, None),  # 20
        (INF, 1.7, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6982836B2/embodiment-1")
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
