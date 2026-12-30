"""Camera lens, 9 elements, 11.6 mm, f/7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.58  # no value depends on it
DISTANCE = 206.8  # of the object

ROWS = [  # radius, thickness, index
    (INF, 1.57, 1.51633),  # 1
    (INF, 1.8842, None),
    (30.102, 2.6763, 1.64769),
    (INF, 0.0669, None),
    (28.7451, 1.2043, 1.6968),  # 5
    (9.5362, 13.8229, None),
    (58.2349, 2.0072, 1.755),
    (16.2469, 4.4493, None),
    (INF, 1.5991, 1.72916),
    (3.5648, 4.0278, 1.60342),  # 10
    (-28.4373, 0.3212, None),
    (INF, 1.5188, None),
    (-19.2684, 2.6763, 1.7495),
    (-7.895, 1.0437, 1.80518),
    (65.5036, 0.6222, None),  # 15
    (INF, 1.6392, 1.62041),
    (-11.2156, 0.0669, None),
    (-67.6787, 1.9336, 1.62041),
    (-10.6054, 0.1338, None),
    (INF, 1.4719, None),  # 20
    (INF, 5.9079, None),
    (INF, 9.3669, 1.51663),
    (INF, 19.9717, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-6")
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
