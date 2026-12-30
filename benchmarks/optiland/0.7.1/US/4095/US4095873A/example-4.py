"""Camera lens, 11 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (427.02, 34.858, 1.618),  # 1
    (1503.451, 0.485, None),
    (139.474, 7.069, 1.62041),
    (77.004, 29.367, None),
    (129.595, 5.908, 1.618),  # 5
    (81.507, 15.705, None),
    (148.761, 5.37, 1.62041),
    (75.801, 23.062, None),
    (INF, 7.282, 1.51633),
    (INF, 1.876, None),  # 10
    (357.74, 10.712, 1.6935),
    (382.976, 79.048, 1.80518),
    (-713.896, 13.592, None),
    (628.8, 56.899, 1.72),
    (-160.17, 0.388, None),  # 15
    (-723.035, 5.819, 1.84666),
    (189.463, 16.275, None),
    (1358.156, 47.573, 1.757),
    (-197.235, 0.485, None),
    (285.591, 5.81, 1.84666),  # 20
    (180.289, 33.113, 1.618),
    (-450.043, 178.65, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4095873A/example-4")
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
print(json.dumps(out))
