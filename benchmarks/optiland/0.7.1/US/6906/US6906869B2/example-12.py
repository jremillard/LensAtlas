"""Zoom lens, 8 elements, 29.039 to 120.845 mm, f/4.96 to 15.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (13.28, 6.774464),
    2: (5.0, 36.655384),
    3: (0.99, 96.934232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-6.966, 0.000140718, 6.67089e-07, 1.02577e-08, -1.44753e-10),
    11: (-60.073, -4.22058e-05, 1.39433e-06, -1.11409e-08, 7.73288e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-19.859, 1.6, 1.804),  # 1
        (312.909, 0.2, None),
        (32.995, 2.0, 1.58423),
        (74.21, 0.99, None),
        (-92.564, 1.2, 1.804),  # 5
        (33.249, 3.75, 1.48749),
        (-18.216, 0.2, None),
        (25.563, 5.08, 1.497),
        (-15.464, 1.0, None),
        (INF, d10, None),  # 10
        (-41.395, 2.0, 1.58423),
        (-35.088, 0.2, None),
        (-136.686, 2.3, 1.54072),
        (-37.701, 4.29, None),
        (-10.5, 1.6, 1.741),  # 15
        (-95.688, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6906869B2/example-12")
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
