"""Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (0.58828, 0.08629, 1.8061),  # 1
    (1.42115, 0.0025, None),
    (0.30421, 0.10346, 1.60311),
    (0.854, 0.00065, None),
    (0.84111, 0.02, 1.68893),  # 5
    (0.2286, 0.27228, None),
    (-0.32874, 0.0225, 1.6727),
    (-6.92733, 0.07435, 1.8061),
    (-0.53667, 0.0025, None),
    (-25.61956, 0.09827, 1.7725),  # 10
    (-0.6383, 0.5780769, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4784480A/example-2")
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
out["f_a"] = None  # this program cannot calculate it
out["f_b"] = None  # this program cannot calculate it
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
