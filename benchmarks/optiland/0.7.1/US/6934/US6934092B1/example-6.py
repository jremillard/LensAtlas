"""Zoom lens, 7 elements, 1 to 2.97 mm, f/2.85 to 5.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d13, d15
    1: (2.72, 1.66, 0.53, 0.5266594),
    2: (0.54, 0.5, 1.6, 0.5262777),
    3: (0.43, 0.29, 1.91, 0.5200551),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.382272, -0.0551425, -0.0271024, -0.0656724, 0.0465365),
    13: (4.61127, 0.0979659, 0.247713, -0.37365, -0.728627),
}  # fmt: skip


def rows(d8, d9, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (28.187, 0.4, 1.84666),  # 1
        (-26.411, 0.05, None),
        (4.823, 0.27, 1.772499),
        (1.788, 0.31, None),
        (3.037, 0.21, 1.693501),  # 5
        (1.324, 0.63, None),
        (1.532, 0.4, 1.698947),
        (1.934, d8, None),
        (INF, d9, None),
        (1.124, 0.69, 1.583126),  # 10
        (-2.052, 0.04, None),
        (-32.29, 0.72, 1.805181),
        (1.742, d13, None),
        (INF, 0.82, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-6")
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
