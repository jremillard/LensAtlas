"""Zoom lens, 13 elements, 76.84 to 189.52 mm, f/4.6. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d23
    1: (1.16, 18.68, 49.62455),
    2: (26.51, 15.82, 48.70661),
    3: (63.38, 5.11, 43.04718),
}


def rows(d3, d8, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (77.18, 2.42, 1.80518),  # 1
        (43.88, 10.45, 1.58267),
        (-294.75, d3, None),
        (-584.03, 1.28, 1.7725),
        (50.01, 1.78, None),  # 5
        (-52.8, 2.01, 1.7725),
        (28.93, 3.38, 1.84666),
        (198.07, d8, None),
        (214.01, 3.9, 1.60729),
        (-42.52, 0.2, None),  # 10
        (40.91, 5.18, 1.51742),
        (-32.9, 1.44, 1.80518),
        (357.44, 1.0, None),
        (INF, 23.93, None),
        (97.29, 3.79, 1.53256),  # 15
        (-83.34, 0.1, None),
        (113.55, 1.9, 1.7859),
        (36.07, 3.47, 1.56732),
        (138.27, 10.65, None),
        (-374.98, 3.53, 1.65844),  # 20
        (-43.35, 10.85, None),
        (-24.92, 2.39, 1.62374),
        (3882.89, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4842385A/example-1")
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
