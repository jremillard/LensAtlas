"""Zoom lens, 7 elements, 5.3 to 15 mm, f/3.49 to 6.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (18.04385, 3.80248, 2.931928),
    2: (9.59417, 7.99328, 2.931998),
    3: (4.52069, 15.10342, 2.932146),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.000509778, 4.10054e-05, -2.66028e-06, 5.65286e-08),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (45.9976, 2.5, 1.80518),  # 1
        (-25.3399, 0.8, 1.66672),
        (7.6532, d3, None),
        (INF, 1.6, None),
        (17.6342, 1.0, 1.804),  # 5
        (-24.2545, 0.1, None),
        (5.8985, 2.0, 1.804),
        (58.1685, 0.75, 1.80518),
        (4.2769, d9, None),
        (10.6164, 2.0, 1.58313),  # 10
        (-32.4581, 0.3, None),
        (INF, 2.17, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-7")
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
