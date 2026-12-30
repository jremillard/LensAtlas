"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14. Optiland 0.7.1.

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

POSITIONS = {  # d8, d14
    1: (10.935, 8.1515),
    2: (2.1859, 54.2913),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.1081161, 3.532647762897e-05, -2.919501416924e-07, 2.930782487008e-09, -6.681419507414e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (11.57596, 1.45, 1.632),  # 1
        (19.13213, 1.1161, None),
        (-15.9613, 2.75, 1.835),
        (9.19032, 3.2, 1.497),
        (-14.82112, 1.9, None),  # 5
        (24.54854, 3.2, 1.5714),
        (-14.09705, 0.8, None),
        (INF, d8, None),
        (-52.01237, 2.75, 1.79062),
        (-14.9059, 1.7941, None),  # 10
        (-11.64993, 0.8, 1.85),
        (-26.47213, 1.4372, None),
        (-14.44162, 0.8, 1.835),
        (-189.84079, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986821A/embodiment-2")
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
print(json.dumps(out))
