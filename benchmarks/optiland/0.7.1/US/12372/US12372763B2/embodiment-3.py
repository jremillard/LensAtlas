"""Zoom lens, 21 elements, 7.8 to 170.11 mm, f/1.8 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 24
EPD = 0.39  # no value depends on it

POSITIONS = {  # d11, d18, d21, d23
    1: (0.39, 60.06, 6.57, 3.75),
    2: (33.23, 13.48, 15.95, 8.1),
    3: (55.49, 11.78, 1.42, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (-0.695534, 1.29096e-06, 3.74923e-10, 5.46374e-12, -1.71339e-14, 9.53627e-18),
}  # fmt: skip


def rows(d11, d18, d21, d23):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (-190.007, 2.3, 1.72047),  # 1
        (156.768, 4.87, None),
        (694.892, 2.2, 1.84666),
        (275.524, 8.7, 1.43875),
        (-179.515, 0.4, None),  # 5
        (166.357, 10.9, 1.43387),
        (-137.515, 7.02, None),
        (130.075, 7.65, 1.5924),
        (-477.969, 0.15, None),
        (62.052, 6.2, 1.72916),  # 10
        (125.67, d11, None),
        (65.339, 1.0, 1.883),
        (14.55, 6.16, None),
        (-44.448, 6.77, 1.8081),
        (-12.423, 0.75, 1.883),  # 15
        (88.606, 0.18, None),
        (30.523, 2.44, 1.6668),
        (92.262, d18, None),
        (-37.712, 0.75, 1.757),
        (67.757, 2.32, 1.84649),  # 20
        (-717.839, d21, None),
        (93.745, 4.84, 1.64),
        (-45.035, d23, None),
        (INF, 2.0, None),
        (56.188, 6.38, 1.51742),  # 25
        (-36.997, 1.0, 1.834),
        (-181.518, 3.0, None),
        (INF, 17.45, 1.83481),
        (INF, 17.27, None),
        (-50.475, 3.08, 1.59551),  # 30
        (-31.933, 0.14, None),
        (-153.829, 0.8, 1.801),
        (36.989, 5.2, 1.51823),
        (-76.826, 0.15, None),
        (100.83, 6.31, 1.48749),  # 35
        (-24.223, 0.85, 1.883),
        (-69.487, 0.22, None),
        (55.839, 4.17, 1.51633),
        (-68.775, 4.5, None),
        (INF, 33.0, 1.60859),  # 40
        (INF, 13.2, 1.51633),
        (INF, 6.95, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372763B2/embodiment-3")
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
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
print(json.dumps(out))
