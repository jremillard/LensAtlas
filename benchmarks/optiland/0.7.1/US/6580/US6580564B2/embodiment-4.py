"""Wide-angle zoom projection lens, 1.1 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d15, d18, d21
    1: (INF, 0.878, 0.559, 0.76, 0.663, 0.55),
    2: (INF, 0.878, 0.461, 0.695, 0.743, 0.632),
    3: (INF, 0.878, 0.404, 0.659, 0.689, 0.778),
    4: (36.86, 0.704, 0.745, 0.76, 0.663, 0.55),
    5: (36.86, 0.704, 0.648, 0.695, 0.743, 0.632),
    6: (36.86, 0.704, 0.591, 0.659, 0.689, 0.778),
}


def rows(d6, d9, d15, d18, d21):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (3.72, 0.706, 1.72916),  # 1
        (9.41, 0.048, None),
        (2.529, 0.151, 1.83481),
        (1.316, 0.704, None),
        (12.409, 0.134, 1.834),  # 5
        (1.486, d6, None),
        (-2.732, 0.1, 1.83481),
        (3.396, 0.425, 1.68893),
        (-2.906, d9, None),
        (-34.977, 0.24, 1.83481),  # 10
        (-3.164, 0.058, None),
        (4.702, 0.184, 1.80518),
        (-1235.18, 0.094, None),
        (-4.64, 0.1, 1.7859),
        (-17.464, d15, None),  # 15
        (25.385, 0.307, 1.56384),
        (-1.381, 0.116, 1.834),
        (-2.036, d18, None),
        (1.349, 0.17, 1.83481),
        (-11.991, 0.057, 1.7552),  # 20
        (1.103, d21, None),
        (-1.247, 0.07, 1.84666),
        (2.645, 0.347, 1.497),
        (-1.887, 0.105, None),
        (24.567, 0.376, 1.6968),  # 25
        (-2.073, 0.01, None),
        (3.141, 0.303, 1.84666),
        (-9.577, 0.234, None),
        (INF, 1.433, 1.51633),
        (INF, 0.3271166, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580564B2/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
