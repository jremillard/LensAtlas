"""Zoom lens, 7 elements, 30.63 to 86.6 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (14.109, 13.408, 10.9),
    2: (10.929, 5.876, 36.1),
    3: (7.596, 1.402, 76.37),
}


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (26.0035, 1.5, 1.71616),  # 1
        (13.0257, 8.023, None),
        (23.896, 4.0, 1.76167),
        (34.2671, d4, None),
        (INF, 3.045, None),  # 5
        (53.129, 4.039, 1.48914),
        (-24.6319, 0.28, None),
        (373.842, 7.0, 1.48914),
        (-11.3452, 1.2, 1.76167),
        (-20.1044, d10, None),  # 10
        (-27.4405, 4.899, 1.76167),
        (-17.3869, 3.428, None),
        (-15.0024, 1.5, 1.71616),
        (132.817, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5461512A/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg_1"] = focal_length(build(table[0:4]))
out["fg_2"] = focal_length(build(table[5:10]))
out["fg_3"] = focal_length(build(table[10:14]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
