"""Macro lens, 11 elements, 51.009 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-35.941, 2.0, 1.64769),  # 1
    (-70.445, 1.4, None),
    (-910.133, 3.99, 1.7725),
    (-51.742, 0.1, None),
    (43.701, 4.34, 1.72916),  # 5
    (3929264.108, 0.1, None),
    (24.021, 2.8, 1.52249),
    (28.431, 5.16, None),
    (-861.896, 1.3, 1.59551),
    (19.55, 3.31, None),  # 10
    (INF, 5.78, None),
    (-20.465, 1.35, 1.58144),
    (99.536, 0.91, None),
    (-257.77, 4.5, 1.497),
    (-28.944, 0.3, None),  # 15
    (53.287, 6.17, 1.7725),
    (-59.475, 0.5, None),
    (-17636653.385, 1.38, 1.51742),
    (36.329, 1.73, None),
    (96.18, 1.68, 1.76182),  # 20
    (40.845, 4.86, 1.741),
    (-53.026, 35.06, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747817B2/example-2")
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
