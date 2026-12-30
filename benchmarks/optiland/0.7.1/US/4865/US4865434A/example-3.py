"""Zoom lens, 15 elements, 77.6 to 295 mm, f/4.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d26
    1: (1.16, 26.56, 53.369119),
    2: (59.65, 13.18, 53.371336),
    3: (72.99, 1.58, 53.392884),
}


def rows(d5, d11, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (186.99, 2.6, 1.80518),  # 1
        (90.65, 7.8, 1.60311),
        (-495.06, 0.1, None),
        (111.68, 4.0, 1.49831),
        (1313.91, d5, None),  # 5
        (-1965.21, 3.0, 1.76182),
        (-54.06, 1.5, 1.834),
        (49.19, 2.83, None),
        (-44.17, 1.5, 1.7725),
        (35.04, 3.0, 1.84666),  # 10
        (-1012.1, d11, None),
        (INF, 1.59, None),
        (77.1, 5.0, 1.51633),
        (-45.52, 0.1, None),
        (45.54, 6.6, 1.48749),  # 15
        (-34.3, 1.98, 1.8061),
        (85.82, 0.1, None),
        (25.2, 2.92, 1.76182),
        (21.32, 5.29, 1.51633),
        (133.71, 26.76, None),  # 20
        (-95.28, 3.53, 1.56732),
        (-43.61, 2.79, None),
        (-17.31, 1.1, 1.7725),
        (-36.66, 8.47, None),
        (128.49, 3.78, 1.78472),  # 25
        (7255.88, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4865434A/example-3")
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
