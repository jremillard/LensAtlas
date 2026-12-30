"""Endoscope objective, 5 elements, 0.959 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it
DISTANCE = 5.207  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.204, 1.768),  # 1
    (0.771, 0.4, None),
    (1.658, 0.468, 1.923),
    (6.385, 0.297, None),
    (-2.144, 0.204, 1.883),  # 5
    (-2.181, 0.099, None),
    (INF, 0.031, None),
    (INF, 0.412, 1.772),
    (-1.058, 0.051, None),
    (INF, 0.408, 1.523),  # 10
    (INF, 0.031, None),
    (INF, 0.612, 1.523),
    (INF, 0.424, None),
    (4.279, 0.877, 1.523),
    (INF, 0.02, 1.51),  # 15
    (INF, 0.408, 1.611),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8724230B2/example-2-close-up")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
