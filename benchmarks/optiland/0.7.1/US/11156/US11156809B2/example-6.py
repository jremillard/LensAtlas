"""Lens for one eye of a stereo endoscope, 9 elements, 2.012 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.1  # no value depends on it
DISTANCE = 94.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.59, 1.8061),  # 1
    (2.356, 0.82, None),
    (7.156, 0.47, 1.72916),
    (3.03, 0.53, None),
    (20.454, 0.86, 1.883),  # 5
    (-7.742, 0.12, None),
    (5.188, 0.76, 1.883),
    (14.724, 0.41, None),
    (INF, 0.53, None),
    (-6.22, 0.82, 1.883),  # 10
    (-5.026, 0.12, None),
    (-42.83, 0.82, 1.883),
    (-4.84, 0.12, None),
    (6.109, 1.59, 1.58913),
    (-2.461, 0.41, 1.92286),  # 15
    (-16.886, 1.31, None),
    (11.356, 0.65, 1.883),
    (INF, 0.52, None),
    (INF, 0.59, 1.51633),
    (INF, 0.02, 1.51),  # 20
    (INF, 0.47, 1.51009),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
