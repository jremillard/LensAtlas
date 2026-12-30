"""Viewfinder, angular magnification 0.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (33.142, 2.0, 1.49171),  # 1
    (-9.632, 9.43, None),
    (7.799, 4.28, 1.49171),
    (INF, 30.49, None),
    (20.766, 2.43, 1.6968),  # 5
    (-7.369, 0.15, None),
    (-6.828, 0.72, 1.58347),
    (-45.349, 31.19, None),
    (10.627, 3.2, 1.49171),
    (INF, 24.86, None),  # 10
    (INF, 1.5, 1.49171),
    (-20.0, 0.15, None),
    (20.0, 1.5, 1.49171),
    (INF, 16.0, None),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4964686A/example-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


out = {}
out["fp"] = focal_length(build(ROWS[4:6]))
out["fn"] = focal_length(build(ROWS[6:8]))
print(json.dumps(out))
