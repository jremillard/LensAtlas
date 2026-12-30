"""Endoscope objective, 5 elements, f/4.369. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.081  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.55, 1.7682),  # 1
    (INF, 0.2, None),
    (INF, 0.2468, 1.58913),
    (0.9879, 0.1829, None),
    (2.5875, 0.3769, 1.883),  # 5
    (INF, 0.03, None),
    (INF, 0.3, 1.52134),
    (INF, 0.12, None),
    (-2.7902, 0.8986, 1.883),
    (-1.403, 0.08, None),  # 10
    (4.3015, 1.3872, 1.72916),
    (-1.7179, 0.2112, 1.92286),
    (-6.7341, 0.8115, None),
    (INF, 0.5, 1.51633),
    (INF, 0.02, 1.51),  # 15
    (INF, 0.7, 1.61062),
    (INF, 0.025, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8715170B2/example-13")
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
