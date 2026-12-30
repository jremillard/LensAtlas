"""Zoom lens, 5 elements, 4.50 to 10.00 mm, f/3.5 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (6.49, 4.3, 1.03839),
    2: (2.5, 6.03, 1.040421),
    3: (0.34, 8.11, 1.045301),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00079607, -0.00010315, 7.3872e-06),
    4: (0.0, -0.00079657, -0.00016435, 0.0),
    9: (0.0, -3.4487e-05, -0.00056528, 0.0),
    10: (0.0, 0.01732, 0.0026085, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (125.0, 0.6, 1.78619),  # 1
        (3.446, 0.98, None),
        (6.162, 1.0, 1.60585),
        (50.043, d4, None),
        (INF, 0.5, None),  # 5
        (3.42, 1.46, 1.77671),
        (-5.541, 1.19, 1.834),
        (3.176, 0.38, None),
        (2.489, 1.37, 1.66626),
        (6.55, d10, None),  # 10
        (INF, 0.9, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177096B2/embodiment-1")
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
