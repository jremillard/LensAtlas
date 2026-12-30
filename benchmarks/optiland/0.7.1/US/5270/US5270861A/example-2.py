"""Compact zoom lens for 35 mm film, f = 26.01 to 49.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7
    1: (3.9,),
    2: (6.8,),
    3: (9.98,),
}


def rows(d7):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-13.45, 1.23, 1.72783),  # 1
        (-19.27, 1.0, None),
        (INF, 1.01, None),
        (17.25, 4.29, 1.76867),
        (13.18, 0.37, None),  # 5
        (17.12, 5.91, 1.62554),
        (-12.86, d7, None),
        (-10.27, 1.5, 1.5189),
        (356.34, 35.2537, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5270861A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
out["front_f"] = focal_length(build(table[0:7]))
out["rear_f"] = focal_length(build(table[7:9]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["front_bf"] = None  # this program cannot calculate it
print(json.dumps(out))
