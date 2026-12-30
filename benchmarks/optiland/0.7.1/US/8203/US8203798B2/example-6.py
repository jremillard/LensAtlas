"""Endoscope objective with focusing, 5 elements, 1.68 mm, f/7.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 7
EPD = 0.082  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.28, 0.91),
    2: (0.67, 0.52),
}


def rows(d4, d6):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (17.836, 0.45, 1.88814),  # 1
        (1.061, 0.71, None),
        (INF, 0.3, 1.51564),
        (INF, d4, None),
        (1.423, 0.46, 1.59911),  # 5
        (1.676, d6, None),
        (INF, 0.24, None),
        (7.8, 0.94, 1.77621),
        (-3.339, 1.18, None),
        (3.041, 1.51, 1.48915),  # 10
        (-2.041, 0.39, 1.9343),
        (-5.339, 0.58, None),
        (INF, 0.4, 1.52498),
        (INF, 1.42, None),
        (INF, 0.8, 1.51825),  # 15
        (INF, 0.65, 1.50801),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-6")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
