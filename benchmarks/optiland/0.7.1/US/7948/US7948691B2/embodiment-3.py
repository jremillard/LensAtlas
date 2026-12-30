"""Telephoto lens, 16 elements, 390.06 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (231.11, 17.35, 1.48749),  # 1
    (-558.109, 51.15, None),
    (131.64, 20.12, 1.43387),
    (-260.094, 0.22, None),
    (-254.979, 4.0, 1.65412),  # 5
    (226.567, 20.15, None),
    (69.726, 14.2, 1.43387),
    (210.857, 1.03, None),
    (65.119, 6.0, 1.51633),
    (46.496, 20.21, None),  # 10
    (-2436.427, 2.0, 1.8448),
    (177.579, 2.59, None),
    (1091.298, 4.0, 1.92286),
    (-207.015, 2.0, 1.65412),
    (393.677, 43.82, None),  # 15
    (INF, 10.26, None),
    (325.034, 2.18, 1.7495),
    (47.631, 7.74, 1.72916),
    (-282.501, 5.87, None),
    (88.239, 5.26, 1.84666),  # 20
    (-142.51, 1.71, 1.713),
    (46.34, 5.01, None),
    (-193.013, 1.67, 1.883),
    (85.178, 7.35, None),
    (105.584, 5.03, 1.7495),  # 25
    (-315.066, 4.43, None),
    (73.759, 6.73, 1.65412),
    (-153.022, 2.0, 1.92286),
    (351.555, 18.75, None),
    (INF, 2.2, 1.51633),  # 30
    (INF, 67.373283, None),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7948691B2/embodiment-3")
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
