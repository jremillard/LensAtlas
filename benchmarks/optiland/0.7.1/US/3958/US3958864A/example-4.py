"""Camera lens, 8 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.8875, 0.0558, 1.623),  # 1
    (0.7626, 0.3876, None),
    (-2.4, 0.4348, 1.645),
    (-1.6645, 0.01, None),
    (0.8518, 0.062, 1.744),  # 5
    (0.61, 0.3232, None),
    (0.8942, 0.5194, 1.744),
    (-0.707, 0.1008, 1.669),
    (-2.3013, 0.1462, None),
    (-0.9297, 0.0421, 1.847),  # 10
    (1.3678, 0.0692, None),
    (-2.8018, 0.0967, 1.732),
    (-0.8018, 0.0033, None),
    (148.81, 0.131, 1.742),
    (-1.175335, 1.2587, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-4")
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
