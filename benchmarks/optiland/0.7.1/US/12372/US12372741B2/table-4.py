"""Telephoto lens, 19 elements, 390 mm, f/5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (129.411, 6.119, 1.497),  # 1
    (4105.548, 0.3, None),
    (61.73, 9.074, 1.437),
    (230.361, 35.312, None),
    (48.186, 5.994, 1.437),  # 5
    (581.0, 2.0, 1.90265),
    (34.413, 2.138, None),
    (35.952, 5.925, 1.437),
    (353.395, 6.718, None),
    (70.865, 4.563, 1.66382),  # 10
    (-93.974, 1.3, 1.7859),
    (95.404, 12.499, None),
    (INF, 3.0, None),
    (9370.67, 1.2, 1.497),
    (37.965, 21.414, None),  # 15
    (-85.435, 2.194, 1.48749),
    (-44.298, 1.5, None),
    (442.035, 2.7, 1.595509),
    (-37.068, 1.2, 1.59319),
    (43.657, 2.0, None),  # 20
    (-387.508, 1.2, 1.59349),
    (68.415, 2.0, None),
    (30.027, 6.83, 1.58144),
    (-33.765, 1.4, 1.59319),
    (639.49, 2.5, None),  # 25
    (97.03, 1.4, 1.92286),
    (20.045, 6.147, 1.62004),
    (-13075.855, 4.849, None),
    (-31.154, 1.4, 1.816),
    (42.152, 7.769, 1.738),  # 30
    (-42.051, 0.2, None),
    (45.857, 4.009, 1.60342),
    (125.0, 54.58616, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12372741B2/table-4")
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
