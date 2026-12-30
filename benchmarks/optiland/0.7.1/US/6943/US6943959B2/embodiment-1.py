"""Endoscope objective with two magnifications, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d14, d19
    1: (2.233, 0.272, -0.02447666),
    2: (0.359, 2.147, -0.02505287),
}


def rows(d7, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.2868, 1.883),  # 1
        (0.7535, 0.5593, None),
        (INF, 1.9728, 1.8061),
        (INF, 0.3944, None),
        (-1.8851, 0.1793, 1.69895),  # 5
        (INF, 0.7171, 1.51633),
        (-1.3432, d7, None),
        (2.5757, 1.7927, 1.755),
        (-3.8567, 0.5737, None),
        (-1.6457, 0.2868, 1.69895),  # 10
        (-4.7739, 0.1793, None),
        (32.9057, 0.8605, 1.72916),
        (9.6042, 0.0717, None),
        (INF, d14, None),
        (INF, 0.4446, 1.514),  # 15
        (INF, 1.4342, None),
        (INF, 0.5737, 1.51633),
        (INF, 0.5737, 1.52),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6943959B2/embodiment-1")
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
print(json.dumps(out))
