"""Zoom lens, 9 elements, 1 to 3 mm, f/2.55 to 4.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d14, d19
    1: (2.96, 0.54, 0.7, 0.0113025),
    2: (1.49, 1.95, 0.26, -0.001970785),
    3: (0.28, 3.18, 0.31, -0.001575279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0250462, 0.0163662, -0.0106286, 0.00652447),
    8: (0.0, -0.0741926, -0.0323268, -0.150837, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (7.848, 0.17, 1.7725),  # 1
        (1.894, 0.08, None),
        (2.942, 0.22, 1.8061),
        (1.25, 0.34, None),
        (1.735, 0.35, 1.84666),  # 5
        (3.718, d6, None),
        (INF, 0.14, None),
        (0.881, 0.39, 1.8061),
        (3.976, 0.14, 1.84666),
        (0.784, 0.14, None),  # 10
        (3.751, 0.27, 1.72916),
        (-2.716, d12, None),
        (3.953, 0.32, 1.48749),
        (-5.192, d14, None),
        (INF, 0.25, 1.54771),  # 15
        (INF, 0.14, None),
        (INF, 0.14, 1.51633),
        (INF, 0.17, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6744564B2/example-5")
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
