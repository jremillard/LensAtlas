"""Zoom lens, 14 elements, 0.359 to 2.666 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.018  # no value depends on it

POSITIONS = {  # d7, d12, d14, d26
    1: (0.04, 1.399, 0.023, 0.6498443),
    2: (0.88, 0.38, 0.202, 0.6502554),
    3: (1.332, 0.106, 0.024, 0.652686),
}


def rows(d7, d12, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (6.299, 0.1, 1.805),  # 1
        (1.992, 0.384, 1.62),
        (INF, 0.005, None),
        (2.79, 0.13, 1.658),
        (5.12, 0.005, None),  # 5
        (1.906, 0.254, 1.658),
        (8.868, d7, None),
        (6.205, 0.045, 1.691),
        (0.524, 0.204, None),
        (-0.894, 0.045, 1.62),  # 10
        (0.761, 0.135, 1.805),
        (15.587, d12, None),
        (-0.867, 0.05, 1.784),
        (-2.201, d14, None),
        (1.399, 0.12, 1.691),  # 15
        (-1.745, 0.045, None),
        (INF, 0.249, 1.517),
        (INF, 0.09, None),
        (2.187, 0.105, 1.744),
        (-3.174, 0.025, None),  # 20
        (0.74, 0.12, 1.744),
        (INF, 0.037, None),
        (-0.986, 0.349, 1.847),
        (0.574, 0.06, None),
        (1.692, 0.234, 1.735),  # 25
        (-0.593, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4066340A/table-c")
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
out["f_a"] = focal_length(build(table[0:7]))
out["f_b"] = focal_length(build(table[7:12]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
