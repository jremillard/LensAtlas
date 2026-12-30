"""Zoom lens, 12 elements, 11 to 22 mm, f/3.78 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.55  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (17.69, 3.66, 3.62, 11.27),
    2: (8.89, 3.02, 4.26, 17.83),
    3: (3.0, 1.3, 5.98, 28.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.54449, 6.5936e-06, 1.3705e-08, 8.5783e-11, 9.8148e-12),
    17: (0.0, 0.00015302, 1.329e-06, 4.4175e-09, 2.4817e-10),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (34.122, 1.6, 1.58313),  # 1
        (8.028, 9.42, None),
        (-71.877, 1.2, 1.7725),
        (17.965, 2.39, None),
        (22.361, 3.69, 1.8),  # 5
        (-196.84, d6, None),
        (-118.088, 1.92, 1.48749),
        (-27.338, 3.5, None),
        (INF, 2.0, None),
        (13.335, 7.54, 1.48749),  # 10
        (-15.343, 0.8, 1.834),
        (26.144, 0.15, None),
        (11.701, 3.99, 1.497),
        (-17.985, 0.15, None),
        (-84.127, 5.08, 1.74077),  # 15
        (-8.398, 0.8, 1.854),
        (-59.178, d17, None),
        (146.634, 0.8, 1.834),
        (23.749, d19, None),
        (24.648, 5.3, 1.48749),  # 20
        (-29.395, 0.8, 1.834),
        (-199.614, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8982476B2/example-4")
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
