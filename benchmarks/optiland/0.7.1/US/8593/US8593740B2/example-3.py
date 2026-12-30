"""Camera lens, 11 elements, 50.69 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (47.215, 9.99, 1.83481),  # 1
    (27.409, 4.46, None),
    (69.14, 3.37, 1.84666),
    (23.853, 9.31, None),
    (90.753, 9.99, 1.762),  # 5
    (-41.981, 10.0, 1.48749),
    (36.067, 10.0, 1.757),
    (107.35, 1.61, None),
    (-51.859, 3.94, 1.62041),
    (-28.544, 10.3, None),  # 10
    (INF, 7.68, None),
    (30.634, 5.0, 1.84666),
    (41.579, 6.73, None),
    (-365.39, 1.29, 1.7552),
    (25.245, 12.8, 1.497),  # 15
    (-18.678, 1.59, 1.6935),
    (-41.375, 0.2, None),
    (-117.41, 3.2, 1.83481),
    (-54.649, 61.431474, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8593740B2/example-3")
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
