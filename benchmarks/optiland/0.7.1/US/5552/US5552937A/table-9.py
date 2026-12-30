"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.66 mm, f/2.075 to 3.109. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (14.655, 1.0, 0.5166033),
    2: (1.835, 5.549, 0.5131741),
    3: (1.636, 5.754, 0.5123906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0002081, -1.412e-06, 6.306e-08, 4.72e-12),
    8: (0.0, -0.0006006, -1.794e-06, -1.346e-06, 6.656e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (14.0, 1.0, 1.6779),  # 1
        (6.364, 1.96, None),
        (13.381, 0.8, 1.713),
        (4.879, 2.48, None),
        (6.323, 2.0, 1.80518),  # 5
        (7.698, d6, None),
        (INF, 1.0, None),
        (6.619, 2.0, 1.60311),
        (-16.017, 0.1, None),
        (5.907, 2.6, 1.58913),  # 10
        (-12.369, 0.7, 1.74),
        (3.479, 0.47, None),
        (12.44, 1.4, 1.60342),
        (-14.102, d14, None),
        (INF, 4.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552937A/table-9")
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
