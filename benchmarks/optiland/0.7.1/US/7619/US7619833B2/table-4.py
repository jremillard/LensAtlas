"""Projection lens, 15 elements, 15.93 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius, thickness, index
    (57.024, 2.83, 1.834),  # 1
    (255.876, 1.03, None),
    (43.945, 1.2, 1.834),
    (11.828, 4.86, None),
    (1123.533, 1.2, 1.8042),  # 5
    (22.145, 3.57, None),
    (-30.726, 1.53, 1.834),
    (91.987, 5.93, 1.6727),
    (-24.554, 0.2, None),
    (491.147, 4.61, 1.8042),  # 10
    (-42.678, 6.13, None),
    (-21.826, 3.16, 1.497),
    (-18.064, 27.91, None),
    (-109.522, 3.33, 1.497),
    (-23.604, 0.2, None),  # 15
    (-109.738, 2.18, 1.8061),
    (-41.717, 2.38, None),
    (-18.823, 1.0, 1.834),
    (20.298, 5.57, 1.6727),
    (-67.695, 0.2, None),  # 20
    (43.965, 6.47, 1.497),
    (-23.153, 0.2, None),
    (41.966, 1.2, 1.834),
    (16.723, 7.39, 1.48749),
    (-151.455, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (INF, 3.0, 1.48745),
    (INF, 0.6203419, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7619833B2/table-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
