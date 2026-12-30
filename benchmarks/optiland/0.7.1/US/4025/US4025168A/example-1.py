"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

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
    (282.699, 18.662, 1.618),  # 1
    (1656.318, 0.351, None),
    (132.638, 4.216, 1.51633),
    (58.362, 28.285, None),
    (223.254, 4.239, 1.51823),  # 5
    (71.0, 24.767, None),
    (INF, 5.263, 1.51633),
    (INF, 0.702, None),
    (126.145, 44.704, 1.80518),
    (-5909.84, 10.526, None),  # 10
    (449.925, 30.414, 1.7859),
    (-96.757, 5.649, 1.84666),
    (155.464, 16.408, None),
    (-367.339, 30.418, 1.816),
    (-103.609, 0.565, None),  # 15
    (263.621, 4.211, 1.84666),
    (158.143, 18.993, 1.7725),
    (-394.87, 133.512, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4025168A/example-1")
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
out["f_a"] = focal_length(build(ROWS[0:8]))
out["f_b"] = focal_length(build(ROWS[0:13]))
print(json.dumps(out))
