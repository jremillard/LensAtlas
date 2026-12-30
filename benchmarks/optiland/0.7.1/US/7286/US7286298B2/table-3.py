"""Zoom lens, 11 elements, 8.12 to 53.51 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.41  # no value depends on it

POSITIONS = {  # d3, d10, d17, d19, d23
    1: (0.5, 24.438, 4.506, 5.79, 1.03567),
    2: (14.422, 10.515, 7.298, 7.845, 1.02865),
    3: (22.738, 2.2, 22.985, 4.458, 1.00168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.8556e-06, 1.1548e-06, -2.2496e-08, 3.9198e-10),
    16: (0.0, -0.00026, -6.1032e-06, -2.7922e-07, -3.7085e-10),
    17: (0.0, 4.6e-05, 2.0995e-06, -2.1619e-07, -1.4e-08),
    18: (0.0, -0.00015301, -2.2173e-06, -1.504e-08, -1.3825e-09),
    19: (0.0, -0.00015124, -1.5442e-06, -7.5085e-08, 6.3561e-11),
}  # fmt: skip


def rows(d3, d10, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (27.86, 1.2, 1.84666),  # 1
        (18.743, 4.93, 1.66672),
        (217.061, d3, None),
        (50.983, 1.0, 1.72916),
        (7.815, 4.18, None),  # 5
        (-39.68, 0.05, 1.50706),
        (-57.824, 0.8, 1.72916),
        (32.097, 0.2, None),
        (15.729, 1.84, 1.84666),
        (55.396, d10, None),  # 10
        (12.712, 1.54, 1.72916),
        (250.09, 0.24, None),
        (7.506, 2.38, 1.62299),
        (-81.508, 0.86, 1.69895),
        (6.144, 2.08, None),  # 15
        (12.391, 1.01, 1.525),
        (13.645, d17, None),
        (14.142, 1.87, 1.525),
        (221.05, d19, None),
        (INF, 1.35, 1.5488),  # 20
        (INF, 0.6, None),
        (INF, 0.5, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7286298B2/table-3")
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
