"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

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
    (290.595, 41.024, 1.618),  # 1
    (867.896, 0.488, None),
    (146.068, 5.854, 1.64),
    (70.405, 43.805, None),
    (164.917, 5.854, 1.618),  # 5
    (66.983, 24.732, None),
    (INF, 7.317, 1.51633),
    (INF, 2.439, None),
    (497.78, 9.756, 1.72),
    (243.902, 70.732, 1.80518),  # 10
    (-557.507, 13.659, None),
    (558.663, 49.854, 1.72916),
    (-146.74, 0.39, None),
    (-369.015, 6.829, 1.84666),
    (194.379, 17.024, None),  # 15
    (-1876.346, 5.81, 1.84666),
    (539.834, 29.512, 1.6968),
    (-166.635, 0.488, None),
    (340.673, 26.439, 1.7725),
    (-375.661, 178.161, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4095873A/example-2")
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
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
