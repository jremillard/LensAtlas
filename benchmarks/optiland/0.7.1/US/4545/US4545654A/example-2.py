"""Telephoto lens, 8 elements, 100 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (185.319, 4.926, 1.48749),  # 1
    (-56.145, 0.384, None),
    (41.75, 5.167, 1.497),
    (-178.364, 1.365, None),
    (-71.199, 2.43, 1.7432),  # 5
    (40.589, 0.458, None),
    (30.174, 5.344, 1.497),
    (-299.029, 4.264, None),
    (-108.619, 2.299, 1.8061),
    (159.203, 11.26, None),  # 10
    (-441.007, 2.558, 1.72151),
    (-68.092, 12.358, None),
    (41.764, 2.078, 1.51112),
    (646.371, 6.727, None),
    (35.068, 1.279, 1.51633),  # 15
    (12.132, 30.091259, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4545654A/example-2")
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
