"""Camera lens, 10 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.06896, 0.274276, 1.62299),  # 1
    (26.81329, 0.116872, None),
    (4.11457, 0.103334, 1.62299),
    (0.75189, 0.406824, None),
    (-2.67095, 0.527744, 1.63854),  # 5
    (-1.66321, 0.001945, None),
    (0.79976, 0.109386, 1.744),
    (0.61121, 0.345903, None),
    (0.99589, 0.326579, 1.744),
    (-1.35427, 0.100093, 1.67003),  # 10
    (9.44666, 0.076459, None),
    (-4.6844, 0.165648, 1.70181),
    (-1.24868, 0.134524, None),
    (-1.08993, 0.047369, 1.84666),
    (1.41522, 0.071779, None),  # 15
    (-13.44784, 0.107141, 1.713),
    (-0.92784, 0.006631, None),
    (3.60922, 0.143634, 1.78831),
    (-2.87824, 1.2621, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-11")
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
