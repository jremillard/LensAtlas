"""Zoom lens, 13 elements, 0.449 to 1.798 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.023  # no value depends on it

POSITIONS = {  # d6, d11, d13, d25
    1: (0.03, 1.009, 0.07, 0.6502433),
    2: (0.641, 0.3, 0.168, 0.649232),
    3: (0.947, 0.091, 0.071, 0.6489245),
}


def rows(d6, d11, d13, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (3.102, 0.075, 1.805),  # 1
        (1.499, 0.075, None),
        (1.62, 0.252, 1.603),
        (INF, 0.005, None),
        (1.62, 0.252, 1.603),  # 5
        (INF, d6, None),
        (3.764, 0.05, 1.713),
        (0.571, 0.167, None),
        (-0.722, 0.05, 1.622),
        (0.876, 0.132, 1.805),  # 10
        (-6.448, d11, None),
        (-0.867, 0.05, 1.784),
        (-2.201, d13, None),
        (1.399, 0.12, 1.691),
        (-1.745, 0.045, None),  # 15
        (INF, 0.249, 1.517),
        (INF, 0.09, None),
        (2.187, 0.105, 1.744),
        (-3.174, 0.025, None),
        (0.74, 0.12, 1.744),  # 20
        (INF, 0.037, None),
        (-0.986, 0.349, 1.847),
        (0.574, 0.06, None),
        (1.692, 0.234, 1.735),
        (-0.593, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4066340A/table-a")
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
