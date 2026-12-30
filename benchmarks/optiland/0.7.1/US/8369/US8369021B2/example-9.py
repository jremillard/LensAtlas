"""Zoom lens, 8 elements, 10.25 to 27 mm, f/3.18 to 5.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.00031, 14.8367, 0.500047),
    2: (7.49502, 22.50971, 0.50023),
    3: (0.96317, 33.0669, 0.500616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6526, 3.4731e-05, 5.7359e-07, -4.0968e-09, 3.5914e-11),
    15: (-137.5884, -9.1968e-05, 8.9328e-06, -1.7455e-07, 1.9436e-09),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (39.4187, 1.0, 1.76802),  # 1
        (8.251, 5.99, None),
        (100.0, 1.0, 1.603),
        (26.7669, 1.7494, None),
        (18.6438, 2.0628, 1.84666),  # 5
        (38.9733, d6, None),
        (20.5516, 1.6053, 1.497),
        (-405.999, 1.0, None),
        (INF, 1.0, None),
        (11.8321, 2.5, 1.755),  # 10
        (195.6077, 1.0545, 2.0033),
        (18.5805, 3.5589, None),
        (22.8835, 6.2633, 1.497),
        (-13.2799, 1.0, 1.883),
        (-41.6179, d15, None),  # 15
        (INF, 3.07, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369021B2/example-9")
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
