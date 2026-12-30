"""Camera lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 7.1407  # of the object

ROWS = [  # radius, thickness, index
    (1.23155, 0.06316, 1.61117),  # 1
    (0.70388, 0.28121, None),
    (1.50662, 0.05263, 1.61117),
    (0.9238, 0.20631, None),
    (2.98847, 0.05263, 1.60729),  # 5
    (0.8191, 0.19952, None),
    (1.65922, 0.10526, 1.72342),
    (-10.16219, 0.12219, None),
    (1.08565, 0.38597, 1.60311),
    (-1.46681, 0.29961, None),  # 10
    (-0.63435, 0.03509, 1.74077),
    (2.01901, 0.04912, None),
    (-2.67331, 0.09474, 1.6935),
    (-0.59919, 0.00702, None),
    (85.43513, 0.09123, 1.6935),  # 15
    (-1.33708, 1.4422, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025170A/embodiment-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
