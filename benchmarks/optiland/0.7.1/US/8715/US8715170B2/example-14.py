"""Endoscope objective, 5 elements, f/4.368. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.075  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4716, 1.58913),  # 1
    (1.0848, 0.3523, None),
    (2.9462, 0.8656, 1.883),
    (INF, 0.03, None),
    (INF, 0.3, 1.52134),  # 5
    (INF, 0.12, None),
    (-2.9126, 0.8219, 1.883),
    (-1.4521, 0.08, None),
    (4.2355, 1.1306, 1.72916),
    (-1.8395, 0.1381, 1.92286),  # 10
    (-7.6866, 0.9273, None),
    (INF, 0.5, 1.51633),
    (INF, 0.02, 1.51),
    (INF, 0.7, 1.61062),
    (INF, 0.0262, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8715170B2/example-14")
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
