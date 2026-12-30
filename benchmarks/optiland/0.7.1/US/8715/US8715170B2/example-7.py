"""Endoscope objective, 5 elements, f/4.362. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.076  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.1241, 1.72916),  # 1
    (0.9302, 0.2406, None),
    (1.7492, 0.5938, 1.883),
    (INF, 0.03, None),
    (INF, 0.3, 1.52134),  # 5
    (INF, 0.12, None),
    (-2.7371, 0.9278, 1.883),
    (-1.462, 0.08, None),
    (4.0291, 1.24, 1.72916),
    (-1.686, 0.3, 1.92286),  # 10
    (-7.0976, 0.8288, None),
    (INF, 0.5, 1.51633),
    (INF, 0.02, 1.51),
    (INF, 0.7, 1.61062),
    (INF, 0.0261, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8715170B2/example-7")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
