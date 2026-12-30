"""Camera lens, 9 elements, 1 mm, f/2.8. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (1.64962, 0.06, 1.6228),  # 1
    (0.71623, 0.28, None),
    (14.81481, 0.13, 1.51823),
    (-3.4188, 0.01, None),
    (1.20831, 0.04, 1.62299),  # 5
    (0.49574, 0.23, None),
    (INF, 0.05, 1.68273),
    (0.97761, 0.15, 1.69895),
    (-3.77074, 0.01, None),
    (1.16782, 0.5, 1.64),  # 10
    (-0.88292, 0.134, None),
    (-0.82802, 0.15, 1.76182),
    (1.50082, 0.0625, None),
    (-1.67112, 0.0963, 1.62041),
    (-0.73078, 0.01, None),  # 15
    (100.0, 0.1, 1.6223),
    (-0.90074, 1.5267, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4158482A/embodiment-1")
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
