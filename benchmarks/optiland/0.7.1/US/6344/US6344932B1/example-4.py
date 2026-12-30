"""Zoom lens, 11 elements, 1 to 9.68 mm, f/1.66 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (0.14, 2.7, 1.32, 0.61, 0.5229301),
    2: (2.07, 0.77, 0.68, 1.25, 0.515889),
    3: (2.44, 0.4, 1.48, 0.45, 0.4965237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-1.85765, 0.0310022, 0.00610846, -0.00445233, 0.00212846, 0.0),
    13: (-1.22354, 0.00547986, 0.0145803, -0.00635403, 0.00167104, 0.0),
    16: (-11.1112, 0.100294, -0.0656495, -0.0310781, 0.116172, -0.0739088),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.55, 0.22, 1.84666),  # 1
        (3.593, 1.02, 1.696797),
        (-47.403, 0.05, None),
        (3.292, 0.69, 1.696797),
        (9.151, d5, None),  # 5
        (7.122, 0.14, 1.882997),
        (1.041, 0.46, None),
        (-1.33, 0.14, 1.719995),
        (1.33, 0.48, 1.84666),
        (-13.019, d10, None),  # 10
        (INF, 0.22, None),
        (1.381, 0.89, 1.58313),
        (-5.439, 0.04, None),
        (2.136, 0.15, 1.84666),
        (1.264, d15, None),  # 15
        (2.258, 0.75, 1.58313),
        (-1.731, 0.14, 1.84666),
        (-3.6, d18, None),
        (INF, 0.82, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6344932B1/example-4")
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
