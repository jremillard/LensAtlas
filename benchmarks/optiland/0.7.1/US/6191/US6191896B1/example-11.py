"""Zoom lens, 5 elements, 6.05 to 17.93 mm, f/2.85 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (15.33, 4.42, 7.9, 0.495421),
    2: (4.75, 3.61, 13.84, 0.499336),
    3: (0.8, 3.25, 20.6, 0.494061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000254126, 2.06088e-06, -2.24736e-08, 1.58114e-10),
    11: (0.0, 0.000720047, -4.16218e-05, 9.594e-06, -6.33877e-07),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-56.51, 1.5, 1.72874),  # 1
        (5.501, 1.33, None),
        (7.503, 1.9, 1.847),
        (13.0, d4, None),
        (6.857, 2.3, 1.656555),  # 5
        (-19.132, 0.8, None),
        (INF, 1.2, None),
        (-6.803, 1.0, 1.846659),
        (-370.128, d9, None),
        (10.398, 2.0, 1.583126),  # 10
        (-19.026, d11, None),
        (INF, 3.0, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6191896B1/example-11")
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
