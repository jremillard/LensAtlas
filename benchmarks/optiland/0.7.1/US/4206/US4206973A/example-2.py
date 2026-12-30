"""Wide-angle lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (233.696, 13.45, 1.65844),  # 1
    (962.989, 0.61, None),
    (164.218, 5.31, 1.68893),
    (50.067, 15.95, None),
    (140.4, 10.61, 1.68893),  # 5
    (-897.416, 4.49, None),
    (-452.406, 3.27, 1.65844),
    (48.627, 9.87, None),
    (83.678, 53.37, 1.69895),
    (-313.835, 8.16, None),  # 10
    (417.888, 18.85, 1.7725),
    (-84.507, 7.73, None),
    (-80.807, 3.67, 1.80518),
    (175.545, 3.67, None),
    (-250.479, 9.7, 1.6935),  # 15
    (-67.241, 0.61, None),
    (-480.878, 8.27, 1.6935),
    (-128.052, 147.6, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4206973A/example-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_b"] = focal_length(build(ROWS[0:8]))
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
