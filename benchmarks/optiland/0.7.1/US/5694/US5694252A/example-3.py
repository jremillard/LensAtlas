"""Video zoom lens, 11 elements, 3.52 to 70.44 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.53, 23.9, 7.39, 1.02, 5.202),
    2: (23.06, 1.37, 5.04, 3.37, 5.202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.4401966, -0.0001038386, -2.259916e-07, 3.901238e-09, 1.918904e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (52.147, 0.95, 1.94212),  # 1
        (29.838, 5.26, 1.72682),
        (-542.937, 0.11, None),
        (28.194, 3.28, 1.79766),
        (65.208, d5, None),  # 5
        (82.704, 0.66, 1.82849),
        (7.895, 2.88, None),
        (-10.533, 0.64, 1.77483),
        (6.342, 2.89, 1.82684),
        (128.31, d10, None),  # 10
        (INF, 1.38, None),
        (22.7988, 2.76, 1.59981),
        (-12.402, 0.41, None),
        (-12.172, 0.95, 1.86152),
        (-17.694, d15, None),  # 15
        (18.941, 2.37, 1.57874),
        (-31.121, d17, None),
        (16.706, 0.85, 1.82686),
        (6.837, 0.64, None),
        (12.8, 2.04, 1.46942),  # 20
        (-12.8, 1.0, None),
        (INF, 3.7, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694252A/example-3")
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
out["focal_length_wide"] = focal_length(lens)
print(json.dumps(out))
