"""Zoom lens, 5 elements, 1 to 3.15 mm, f/2.85 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13
    1: (3.89, 0.53, 0.735849),
    2: (0.73, 1.95, 0.728572),
    3: (0.45, 2.35, 0.721194),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.20367, 0.0330556, 0.00780093, -0.00628237, 0.000751183),
    8: (-0.502004, -0.0286958, -0.0557241, 0.0416164, -0.0439216),
    11: (3.95146, 0.126054, -0.0370316, 1.11331, -8.41197),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (2.917, 0.27, 1.772499),  # 1
        (1.371, 0.36, None),
        (2.803, 0.21, 1.693501),
        (1.268, 0.64, None),
        (1.712, 0.4, 1.698947),  # 5
        (2.503, d6, None),
        (INF, 0.29, None),
        (1.127, 0.69, 1.583126),
        (-2.352, 0.04, None),
        (306.001, 0.72, 1.84666),  # 10
        (1.745, d11, None),
        (INF, 0.83, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-2")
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
