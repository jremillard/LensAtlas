"""Camera lens, 8 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.00966, 0.062399, 1.62299),  # 1
    (0.78299, 0.369912, None),
    (-3.39819, 0.537113, 1.65844),
    (-2.00966, 0.002413, None),
    (0.93057, 0.10101, 1.744),  # 5
    (0.61306, 0.275107, None),
    (0.91068, 0.288552, 1.744),
    (-0.84138, 0.347848, 1.63854),
    (-1.80405, 0.132037, None),
    (-0.92388, 0.065846, 1.8466),  # 10
    (1.44334, 0.061365, None),
    (-3.37381, 0.163409, 1.713),
    (-0.78864, 0.003103, None),
    (153.991, 0.131348, 1.75719),
    (-1.392357, 1.2583, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
