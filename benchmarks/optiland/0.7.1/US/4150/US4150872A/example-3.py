"""Wide-angle lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (339.08, 17.02, 1.6968),  # 1
    (998.3, 0.49, None),
    (119.16, 5.83, 1.7725),
    (57.62, 19.59, None),
    (96.47, 5.88, 1.618),  # 5
    (59.64, 11.43, None),
    (99.04, 5.83, 1.618),
    (61.02, 25.38, None),
    (178.13, 47.21, 1.80518),
    (-402.91, 14.59, None),  # 10
    (450.93, 16.0, 1.713),
    (-138.1, 0.49, None),
    (-472.6, 17.45, 1.80518),
    (141.25, 5.83, None),
    (1752.98, 5.88, 1.80518),  # 15
    (157.86, 16.09, 1.51633),
    (-91.78, 0.49, None),
    (-784.69, 13.86, 1.79952),
    (-168.85, 178.623848, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4150872A/example-3")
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
