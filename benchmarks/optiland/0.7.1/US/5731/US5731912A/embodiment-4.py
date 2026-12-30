"""Camera lens, 5 elements, 5.22 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ROWS = [  # radius, thickness, index
    (10.763, 1.0, 1.80518),  # 1
    (-358.102, 0.1, None),
    (22.835, 0.7, 1.7725),
    (3.0, 5.0, None),
    (INF, 2.54, None),  # 5
    (7.026, 0.9, 1.80518),
    (3.123, 2.0, 1.56883),
    (-6.834, 0.1, None),
    (-19.285, 1.0, 1.6516),
    (-8.04, 7.34, None),  # 10
    (INF, 3.32, 1.49782),
    (INF, -0.002957, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5731912A/embodiment-4")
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[9:-1])
print(json.dumps(out))
