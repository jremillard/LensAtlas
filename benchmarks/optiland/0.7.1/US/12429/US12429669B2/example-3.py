"""Wide-angle lens, 11 elements, 2.97 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.15  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.885, 1.9, 2.001),  # 1
    (11.891, 11.21, None),
    (-97.37, 1.05, 1.90043),
    (16.258, 15.0, None),
    (-22.903, 0.85, 1.8515),  # 5
    (24.855, 1.5, None),
    (47.604, 3.57, 1.76182),
    (-17.939, 13.34, None),
    (INF, 11.37, 2.00069),
    (INF, 1.58, None),  # 10
    (70.039, 1.0, 1.7725),
    (12.185, 4.46, 1.51823),
    (-13.095, 3.05, None),
    (-11.269, 1.0, 1.90043),
    (-13.285, 2.0, None),  # 15
    (INF, 2.15, None),
    (INF, 11.37, 2.00069),
    (INF, 2.69, None),
    (25.771, 3.25, 1.51633),
    (108.049, 3.48, None),  # 20
    (12.93, 2.74, 1.51742),
    (-37.831, 0.66, None),
    (48.898, 0.75, 2.001),
    (7.227, 4.57, 1.48749),
    (-27.691, 13.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12429669B2/example-3")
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
