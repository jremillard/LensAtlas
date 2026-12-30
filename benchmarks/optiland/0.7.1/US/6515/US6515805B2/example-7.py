"""Zoom lens, 3 elements, 1.1 to 3.3 mm, f/2.29 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.057  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (5.776, 0.6, 0.2992137),
    2: (1.965, 1.347, 0.2990578),
    3: (0.8, 2.005, 0.2985473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.026532, -0.0050406, 0.00037256, -6.0834e-06),
    2: (0.0, 0.024195, -0.0062748, -0.0011447, 0.00026741),
    3: (0.0, -0.028621, -0.034253, 0.030036, -0.019887),
    4: (0.0, 0.25671, -3.0528, 22.536, -59.558),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-5.0, 0.8, 1.522),  # 1
        (3.209, d2, None),
        (1.371, 2.524, 1.522),
        (-5.023, 0.2, None),
        (INF, d5, None),  # 5
        (INF, 0.8, 1.5168),
        (INF, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-7")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
