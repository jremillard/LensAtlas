"""Zoom lens, 4 elements, 39 to 77.5 mm, f/6.1 to 12.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (18.124, 12.316),
    2: (13.109, 28.492),
    3: (9.555, 51.259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.4038, -2.5204e-05, -4.1381e-06, 3.7364e-07, -9.9985e-09, 2.7255e-11),
    4: (1.5353, 3.7754e-05, -4.5236e-06, 5.0344e-07, -1.3867e-08, 0.0),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-18.57, 1.6, 1.64769),  # 1
        (-52.7, 0.5, None),
        (19.22, 2.1, 1.49241),
        (23.007, 2.77, None),
        (26.31, 5.69, 1.51633),  # 5
        (-15.8, 0.8, None),
        (INF, d7, None),
        (-12.31, 1.5, 1.51633),
        (-146.55, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046455B2/embodiment-2")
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
