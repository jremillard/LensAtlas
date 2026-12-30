"""Folded flat camera lens, 4 mm, 63 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.2  # no value depends on it
DISTANCE = 1031.0  # of the object

ROWS = [  # radius, thickness, index
    (69.82798, 0.62491, 1.5725),  # 1
    (3.08561, 5.58338, None),
    (14.03706, 2.20607, 1.589),
    (-5.85567, 0.27864, None),
    (2.89064, 0.67185, 1.54739),  # 5
    (20.0553, 0.05665, None),
    (INF, 0.17353, None),
    (-16.94942, 0.62243, 1.63636),
    (2.89336, 0.19691, None),
    (9.22677, 1.10781, 1.7552),  # 10
    (2.9943, 0.7747, 1.6516),
    (-7.23099, 5.60296, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6850279B1/table-1")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
