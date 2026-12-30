"""Zoom lens, 9 elements, 39.3 to 106.3 mm, f/3.9 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d14, d18
    1: (1.5, 3.99, 17.66, 7.783839),
    2: (8.73, 4.23, 5.62, 38.25801),
    3: (12.27, 4.55, 1.05, 62.72686),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8
    14: (0.0, -3.20541e-05, 2.15045e-05, 2.30241e-07, -2.37021e-09),
}  # fmt: skip


def rows(d4, d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-47.903, 1.2, 1.84666),  # 1
        (-145.503, 0.15, None),
        (39.074, 2.3, 1.6968),
        (-74.902, d4, None),
        (-13.834, 1.2, 1.51633),  # 5
        (-13.829, 0.7, None),
        (INF, d7, None),
        (-16.903, 0.8, 1.48749),
        (25.98, 0.93, None),
        (21.287, 2.5, 1.84666),  # 10
        (121.182, 1.71, None),
        (29.815, 1.0, 1.84666),
        (11.39, 5.17, 1.58313),
        (-21.338, d14, None),
        (-21.366, 2.6, 1.84666),  # 15
        (-16.241, 1.54, None),
        (-17.189, 1.3, 1.7725),
        (702.648, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5815320A/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
