"""Zoom lens, 18 elements, 36 to 341.89 mm, f/3.4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d29, d32
    1: (1.77, 36.88, 3.32, 20.02, 13.19, 46.57642),
    2: (49.04, 14.79, 15.04, 8.29, 17.72, 64.14732),
    3: (72.21, 3.43, 21.52, 1.82, 2.01, 91.20138),
}


def rows(d5, d13, d19, d22, d29, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (163.039, 3.0, 1.834),  # 1
        (75.046, 9.0, 1.43387),
        (-309.575, 0.2, None),
        (69.657, 6.8, 1.51633),
        (980.529, d5, None),  # 5
        (1186.981, 1.9, 1.83481),
        (34.704, 6.4, None),
        (-94.455, 1.5, 1.804),
        (63.893, 1.0, None),
        (49.378, 5.5, 1.84666),  # 10
        (-55.159, 0.8, None),
        (-55.378, 1.5, 1.804),
        (68.197, d13, None),
        (INF, 1.0, None),
        (77.79, 3.3, 1.618),  # 15
        (-102.393, 0.2, None),
        (35.204, 5.2, 1.48749),
        (-64.255, 1.5, 1.84666),
        (286.183, d19, None),
        (-46.805, 1.5, 1.702),  # 20
        (34.964, 3.8, 1.84666),
        (502.251, d22, None),
        (-105.567, 3.8, 1.6172),
        (-37.048, 0.2, None),
        (112.024, 3.5, 1.60311),  # 25
        (-96.575, 0.2, None),
        (46.294, 6.5, 1.497),
        (-34.57, 1.8, 1.834),
        (282.399, d29, None),
        (145.053, 3.2, 1.69895),  # 30
        (-81.176, 1.5, 1.804),
        (53.655, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189557A/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
