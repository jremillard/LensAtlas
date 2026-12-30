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
    (282.073, 38.39, 1.618),  # 1
    (857.893, 0.488, None),
    (141.907, 5.878, 1.64),
    (68.712, 41.707, None),
    (166.702, 5.854, 1.618),  # 5
    (67.168, 24.878, None),
    (INF, 7.317, 1.51633),
    (INF, 2.537, None),
    (484.917, 76.927, 1.80518),
    (-250.893, 6.244, 1.717),  # 10
    (-574.546, 13.658, None),
    (551.585, 47.659, 1.734),
    (-150.249, 0.39, None),
    (-384.688, 5.854, 1.84666),
    (198.849, 17.268, None),  # 15
    (-1536.502, 5.854, 1.84666),
    (400.41, 32.78, 1.6968),
    (-157.551, 0.488, None),
    (322.741, 26.366, 1.7725),
    (-470.98, 179.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4095873A/example-1")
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
