"""Zoom lens, 5 elements, 39 to 59.03 mm, f/5.4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (11.64, 13.796913),
    2: (7.43, 23.869566),
    3: (3.82, 36.952863),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0509, 1.5149e-05, -1.3595e-07, 0.0),
    4: (12.18, 0.00028025, 0.0, 0.0),
    8: (0.0, -3.2639e-05, -2.512e-07, -1.2684e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (80.141, 1.5, 1.583),  # 1
        (11.688, 0.3, None),
        (7.638, 2.0, 1.492),
        (20.494, 4.0, None),
        (-39.636, 3.45, 1.79952),  # 5
        (-14.418, d6, None),
        (-72.663, 3.0, 1.492),
        (-19.439, 3.68, None),
        (-12.13, 1.2, 1.70154),
        (-146.62, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-10")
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
