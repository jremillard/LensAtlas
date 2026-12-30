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
    (1.47995, 0.06, 1.6228),  # 1
    (0.68227, 0.28, None),
    (13.74382, 0.13, 1.51823),
    (-3.48141, 0.01, None),
    (1.20831, 0.04, 1.62299),  # 5
    (0.49574, 0.23, None),
    (INF, 0.05, 1.70154),
    (0.91224, 0.15, 1.69895),
    (-4.46428, 0.01, None),
    (1.17536, 0.5, 1.6779),  # 10
    (-0.90868, 0.134, None),
    (-0.83132, 0.15, 1.76182),
    (1.49009, 0.0625, None),
    (-1.67112, 0.0963, 1.62041),
    (-0.73078, 0.01, None),  # 15
    (71.94245, 0.1, 1.62299),
    (-0.91166, 1.52779, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4158482A/embodiment-3")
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
