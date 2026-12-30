"""Zoom lens, 10 elements, 7.853 to 45.985 mm, f/2.8 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 20.04, 9.33, 2.21),
    2: (8.8, 8.14, 8.6, 6.37),
    3: (19.39, 1.5, 22.68, 2.35),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.239, -6.46005e-09, 1.85826e-08, -2.59108e-08),
    12: (-4.428, 2.79009e-10, 3.14257e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.986, 1.0, 1.84666),  # 1
        (16.515, 3.8, 1.67003),
        (-244257.033, d3, None),
        (112.654, 0.85, 1.883),
        (9.347, 2.0, None),  # 5
        (18401.111, 0.8, 1.72916),
        (11.494, 1.2, None),
        (12.358, 2.2, 1.84666),
        (53.415, d9, None),
        (INF, 1.0, None),  # 10
        (9.677, 2.3, 1.58313),
        (-25.547, 0.1, None),
        (5.68, 2.3, 1.497),
        (8.984, 0.01, 1.56384),
        (8.984, 0.8, 1.84666),  # 15
        (4.272, d16, None),
        (12.94, 2.2, 1.497),
        (-23190.917, d18, None),
        (INF, 0.95, 1.54771),
        (INF, 0.6, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.59, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7283310B2/example-3")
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
