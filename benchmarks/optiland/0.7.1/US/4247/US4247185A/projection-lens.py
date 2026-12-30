"""Projection lens of a pocket microfilm reader, 100X, 1.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.053  # no value depends on it
DISTANCE = 93.6982  # of the object

ROWS = [  # radius, thickness, index
    (82.6916, 2.9858, 1.591308),  # 1
    (-38.5956, 7.7483, None),
    (12.8025, 1.5, 1.492578),
    (3.8235, 0.9261, None),
    (138.8686, 1.5, 1.492578),  # 5
    (4.3266, 27.1417, None),
    (12.1934, 2.0841, 1.48749),
    (-6.0455, 1.5, 1.717),
    (-11.329, 1.0748, None),
    (INF, 0.5, None),  # 10
    (6.9698, 1.5, 1.48749),
    (-5.9815, 1.5, 1.78472),
    (-38.7259, 0.5, None),
    (4.3593, 3.8411, 1.7335),
    (INF, 1.5004, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4247185A/projection-lens")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
lens = build(ROWS)
out["total_f"] = focal_length(lens)
print(json.dumps(out))
