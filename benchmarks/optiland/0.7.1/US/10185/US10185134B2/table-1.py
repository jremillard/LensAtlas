"""Lens in the form of a ball, solid, 12 mm, f/2.5, 120 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.6  # no value depends on it

ROWS = [  # radius, thickness, index
    (9.725, 2.0, 1.53),  # 1
    (7.725, 0.01, 1.56),
    (7.715, 2.054, 1.80518),
    (5.661, 0.01, 1.56),
    (5.651, 3.826, 1.90366),  # 5
    (1.825, 0.005, 1.315),
    (1.82, 3.64, 1.864),
    (-1.82, 0.01, 1.56),
    (-1.83, 3.826, 1.883),
    (-5.656, 0.01, 1.56),  # 10
    (-5.666, 4.3, 2.02204),
    (-9.966, 0.01, 1.56),
    (-9.976, 2.0, 1.54),
    (-11.976, 0.01, 1.56),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10185134B2/table-1")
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
out["image"] = focus(lens)
print(json.dumps(out))
