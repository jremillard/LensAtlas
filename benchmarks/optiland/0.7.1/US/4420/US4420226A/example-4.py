"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (5.3717, 38.7519, 27.2117, 76.754792),
    2: (47.3717, 19.7043, 4.2593, 76.754742),
    3: (61.3717, 0.6567, 9.3069, 76.75469),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (141.09288, 3.0, 1.80518),  # 1
        (79.3862, 7.0, 1.58913),
        (1862.40677, 0.2, None),
        (109.95322, 5.0, 1.51633),
        (11688.75528, d5, None),  # 5
        (-659.48327, 1.5, 1.6968),
        (50.75848, 3.39374, None),
        (-58.20752, 1.5, 1.6968),
        (45.96319, 3.59112, 1.80518),
        (5835.31044, d10, None),  # 10
        (117.01736, 5.46909, 1.53172),
        (-34.6707, 2.4, 1.80518),
        (-63.11394, d13, None),
        (36.46918, 4.0, 1.641),
        (86.68257, 1.0, None),  # 15
        (58.40588, 2.5, 1.80518),
        (28.51184, 3.95989, 1.5927),
        (71.01742, 35.25631, None),
        (127.66903, 3.5, 1.51602),
        (-108.37253, 2.46855, None),  # 20
        (-29.05086, 1.5, 1.7725),
        (251.80093, 3.85319, 1.64769),
        (-61.00145, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4420226A/example-4")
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
