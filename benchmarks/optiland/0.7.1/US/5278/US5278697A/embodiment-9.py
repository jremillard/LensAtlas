"""Zoom copying lens, 201 to 213 mm F/8, magnification 0.64 to 1.414. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13
    1: (3.542, 14.101, 14.101, 3.542, 447.557),
    2: (1.658, 15.043, 15.043, 1.658, 375.735),
    3: (4.789, 13.477, 13.477, 4.789, 281.188),
}


def rows(d2, d6, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-116.89, 3.0, 1.6545),  # 1
        (-618.28, d2, None),
        (138.82, 22.71, 1.6583),
        (-178.19, 1.74, None),
        (50.61, 14.2, 1.5814),  # 5
        (39.51, d6, None),
        (INF, d7, None),
        (-39.51, 14.2, 1.5814),
        (-50.61, 1.74, None),
        (178.19, 22.71, 1.6583),  # 10
        (-138.82, d11, None),
        (618.28, 3.0, 1.6545),
        (116.89, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5278697A/embodiment-9")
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
out["f_first"] = focal_length(build(table[0:2]))
out["f_front"] = focal_length(build(table[2:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
