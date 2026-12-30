"""Zoom lens, 9 elements, 39 to 135 mm, f/4.8 to 12.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.41, 13.38, 9.99),
    2: (9.68, 7.07, 29.37),
    3: (16.35, 2.3, 67.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 8.6288e-06, -2.5464e-07, 0.0),
    14: (0.0, 7.7628e-05, -4.6815e-07, 9.9224e-09),
    15: (0.0, -1.9268e-05, -3.1624e-07, -2.5345e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-25.16, 1.5, 1.84666),  # 1
        (-34.0, 0.1, None),
        (42.69, 3.4, 1.48749),
        (-42.69, d4, None),
        (-19.5, 1.5, 1.883),  # 5
        (69.97, 0.35, None),
        (24.582, 1.5, 1.834),
        (9.0, 3.84, 1.69895),
        (-43.469, 1.79, None),
        (35.5, 2.0, 1.84666),  # 10
        (14.548, 3.5, 1.66625),
        (-22.071, 1.0, None),
        (INF, d13, None),
        (-49.365, 2.72, 1.58547),
        (-22.95, 3.45, None),  # 15
        (-9.68, 1.5, 1.6968),
        (-132.397, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969880A/example-3")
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
