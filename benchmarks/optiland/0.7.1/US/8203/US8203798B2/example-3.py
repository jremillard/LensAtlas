"""Endoscope objective with focusing, 9 elements, 1.3 mm, f/7.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.064  # no value depends on it

POSITIONS = {  # d12, d14
    1: (0.86, 0.34),
    2: (0.76, 0.44),
}


def rows(d12, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (INF, 0.32, 1.88814),  # 1
        (0.995, 0.51, None),
        (INF, 0.3, 1.51825),
        (INF, 0.96, None),
        (9.465, 0.52, 1.77621),  # 5
        (-0.9, 0.66, 1.85504),
        (-1.411, 0.08, None),
        (-1.362, 0.32, 1.74435),
        (-2.248, 0.02, None),
        (0.917, 0.28, 1.85504),  # 10
        (0.715, 0.35, None),
        (INF, d12, None),
        (4.535, 0.77, 1.48915),
        (-1.59, d14, None),
        (-22.772, 0.32, 1.93429),  # 15
        (2.302, 1.45, 1.48915),
        (-2.273, 0.19, None),
        (-1.834, 0.24, 1.70442),
        (-2.414, 0.15, None),
        (INF, 0.3, 1.52498),  # 20
        (INF, 0.13, None),
        (INF, 0.75, 1.51825),
        (INF, 0.5, 1.50801),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-3")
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
