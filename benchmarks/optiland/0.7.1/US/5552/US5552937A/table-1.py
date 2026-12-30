"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.67 mm, f/2.061 to 3.198. Optiland 0.7.1.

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
    1: (13.072, 1.0, 0.7769805),
    2: (2.646, 5.17, 0.7775541),
    3: (1.688, 6.281, 0.7790154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0002632, 1.277e-06, -5.798e-08, 1.685e-09),
    8: (0.0, -0.0007416, -3.294e-06, -1.715e-06, 7.732e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (19.224, 1.0, 1.6779),  # 1
        (6.088, 1.78, None),
        (15.522, 0.8, 1.7725),
        (4.702, 1.59, None),
        (6.364, 2.0, 1.80518),  # 5
        (10.423, d6, None),
        (INF, 1.0, None),
        (5.898, 2.3, 1.60311),
        (-15.228, 0.1, None),
        (6.82, 2.4, 1.58913),  # 10
        (-6.813, 0.7, 1.71736),
        (3.521, 0.41, None),
        (9.259, 1.4, 1.64769),
        (-23.627, d14, None),
        (INF, 4.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552937A/table-1")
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
