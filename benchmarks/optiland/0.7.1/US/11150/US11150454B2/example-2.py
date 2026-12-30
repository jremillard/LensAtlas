"""Light field camera optics of a microscope, second example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (61.7717, 8.0, 1.48749),  # 1
    (-46.7738, 1.2, 1.801),
    (-139.3052, 3.6367, None),
    (66.2221, 4.463, 1.801),
    (-66.2221, 1.2, 1.6445),  # 5
    (38.0108, 8.7, None),
    (INF, 23.0, 1.51633),
    (INF, 40.0, None),
    (41.0478, 3.0, 1.68893),
    (23.9637, 4.98, None),  # 10
    (27.9811, 9.0, 1.497),
    (-48.3897, 3.44, None),
    (-59.7355, 3.0, 1.68893),
    (59.7355, 42.77, None),
    (178.9415, 4.5, 1.80518),  # 15
    (-100.5222, 84.42, None),
    (15.7517, 8.8, 1.68893),
    (12.2838, 4.54, None),
    (-23.8413, 7.9, 1.80518),
    (16.8959, 5.24, 1.497),  # 20
    (-27.3464, 0.22, None),
    (22.8104, 10.0, 1.497),
    (39.629, 18.18, None),
    (-110.4627, 10.0, 1.80518),
    (-38.4406, 20.0, None),  # 25
    (INF, 6.25, 1.56384),
    (INF, 11.0, None),
    (35.0232, 5.5, 1.497),
    (-64.8748, 4.5, None),
    (-50.5176, 2.0, 1.801),  # 30
    (INF, 41.989, None),
    (62.6438, 3.0, 1.80518),
    (-77.4269, 8.3202, None),
    (-26.963, 2.0, 1.801),
    (40.795, 38.5908, None),  # 35
    (88.3639, 2.8, 1.80518),
    (57.3177, 4.3, None),
    (121.5478, 5.0, 1.497),
    (-35.0232, 22.9, None),  # 39
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11150454B2/example-2")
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
