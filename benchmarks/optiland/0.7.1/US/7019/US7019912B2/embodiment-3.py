"""Zoom lens, 4 elements, 3.2 to 6 mm, f/2.8 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.16  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (4.88, 0.52, 1.33, 0.61),
    2: (2.0, 3.42, 1.31, 0.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0090873, 0.0019047, -0.0073076),
    4: (0.0, 0.037842, -0.013138, 0.0),
    6: (-1.0, -0.010921, 0.012489, 0.0022508),
    7: (0.0, 0.011365, -0.00017371, 0.0),
    8: (0.0, 0.040864, -0.0036035, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 0.8, 1.48749),  # 1
        (3.295, d2, None),
        (2.08, 1.85, 1.49176),
        (-1.924, 0.29, None),
        (-2.101, 0.71, 1.58547),  # 5
        (8.848, d6, None),
        (5.394, 1.45, 1.49176),
        (-18.796, d8, None),
        (INF, 0.5, 1.51633),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7019912B2/embodiment-3")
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
