"""Micrographic lens, 10 elements, 40.4 mm, f/5.6, 1/30. Optiland 0.7.1.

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
DISTANCE = 1197.054  # of the object

ROWS = [  # radius, thickness, index
    (71.913, 11.63, 1.48749),  # 1
    (38.199, 11.37, None),
    (40.073, 8.58, 1.48749),
    (24.243, 34.29, None),
    (26.899, 9.68, 1.726),  # 5
    (-28.461, 3.97, 1.70154),
    (83.38, 1.43, None),
    (83.38, 5.55, 1.713),
    (-64.61, 0.87, None),
    (INF, 0.96, None),  # 10
    (-33.828, 1.58, 1.51454),
    (INF, 0.25, None),
    (-441.682, 5.96, 1.56384),
    (-9.403, 5.73, 1.66446),
    (-26.506, 14.03, None),  # 15
    (-17.896, 3.5, 1.53172),
    (101.558, 5.52, 1.60342),
    (-59.392, 12.21, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682863A/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
