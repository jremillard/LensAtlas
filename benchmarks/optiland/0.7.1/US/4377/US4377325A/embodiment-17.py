"""Zoom lens, 8 elements, 103.28 to 193.59 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d6, d9, d13
    1: (4.908, 43.74, 8.179, 119.490484),
    2: (26.961, 21.687, 30.232, 119.528348),
    3: (41.761, 6.887, 45.032, 119.529761),
}


def rows(d3, d6, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (84.518, 2.5, 1.6398),  # 1
        (46.0, 5.74, 1.641),
        (198.951, d3, None),
        (-78.795, 2.13, 1.56883),
        (36.692, 4.27, 1.78472),  # 5
        (66.303, d6, None),
        (170.898, 2.67, 1.72825),
        (36.304, 7.48, 1.697),
        (-89.32, d9, None),
        (96.33, 4.0, 1.6516),  # 10
        (249.545, 2.43, None),
        (-135.661, 4.0, 1.53256),
        (-255.847, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-17")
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
