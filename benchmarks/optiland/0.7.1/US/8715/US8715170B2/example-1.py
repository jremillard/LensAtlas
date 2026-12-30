"""Endoscope objective, 5 elements, f/4.350. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.076  # no value depends on it
DISTANCE = 36.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.45, 1.7682),  # 1
    (INF, 0.03, None),
    (INF, 0.3, 1.51742),
    (0.977, 0.36, None),
    (3.301, 0.65, 1.883),  # 5
    (INF, 0.03, None),
    (INF, 0.3, 1.52113),
    (INF, 0.12, None),
    (-2.744, 0.93, 1.883),
    (-1.462, 0.08, None),  # 10
    (4.021, 1.24, 1.72916),
    (-1.686, 0.3, 1.92286),
    (-7.128, 0.895, None),
    (INF, 0.5, 1.51633),
    (INF, 0.02, 1.51),  # 15
    (INF, 0.7, 1.61062),
    (INF, 0.0214, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8715170B2/example-1")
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
