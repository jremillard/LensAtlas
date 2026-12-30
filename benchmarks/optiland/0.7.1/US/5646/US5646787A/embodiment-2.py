"""Zoom lens, 6 elements, 39.3 to 101.3 mm, f/4.66 to 9.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (16.5148, 8.326163),
    2: (8.0084, 31.678869),
    3: (2.7, 69.381118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1436, -6.5896e-05, -4.0766e-07, -2.8637e-09, -4.6728e-12, 3.1597e-13),
    7: (3.3297, 5.7785e-05, 5.1396e-07, 4.0435e-10, 2.0221e-11, -1.4738e-13),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (19.9651, 2.0, 1.49241),  # 1
        (13.7522, 5.639, None),
        (68.1636, 1.5, 1.80518),
        (29.1814, 8.64, 1.56873),
        (-15.2156, 1.0, None),  # 5
        (INF, d6, None),
        (-36.5042, 0.1, 1.5254),
        (-88.447, 3.2, 1.59551),
        (-24.2822, 5.139, None),
        (-11.591, 1.5, 1.72916),  # 10
        (-42.5958, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646787A/embodiment-2")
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
