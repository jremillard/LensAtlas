"""Telephoto lens, 8 elements, 100 mm, f/5.71. Optiland 0.7.1.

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
    (66.521, 1.553, 1.48749),  # 1
    (-128.015, 0.383, None),
    (26.444, 2.561, 1.497),
    (-73.748, 0.414, None),
    (-59.018, 1.363, 1.7432),  # 5
    (30.898, 0.334, None),
    (27.564, 2.31, 1.497),
    (-70.358, 6.045, None),
    (-35.301, 0.839, 1.762),
    (63.568, 4.628, None),  # 10
    (-106.265, 1.234, 1.72151),
    (-24.41, 12.258, None),
    (28.885, 1.18, 1.6935),
    (165.409, 2.205, None),
    (-59.655, 0.676, 1.56883),  # 15
    (17.731, 41.367874, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4545654A/example-6")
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
