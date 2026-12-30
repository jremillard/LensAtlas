"""Laser scanning lens, 7 elements, 247.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 1.064  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-183.75849, 4.7318, 1.50853),  # 1
    (94.38621, 7.5, None),
    (-483.85555, 8.55299, 1.56576),
    (-91.36716, 0.39469, None),
    (97.885, 27.81541, 1.5358),  # 5
    (105.0, 28.0, None),
    (-55.93444, 20.58637, 1.7739),
    (-68.25397, 2.6201, None),
    (302.3298, 34.79525, 1.49132),
    (-123.01617, 0.39228, None),  # 10
    (-466.47533, 3.09517, 1.7739),
    (254.84433, 11.26293, None),
    (496.78675, 19.74862, 1.49136),
    (-171.15637, 325.56436, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4396254A/embodiment-2")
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
