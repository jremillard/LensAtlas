"""Telephoto lens, 15 elements, 390.06 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (251.287, 16.4, 1.48749),  # 1
    (-569.439, 47.74, None),
    (134.398, 21.28, 1.43387),
    (-239.479, 0.24, None),
    (-237.555, 4.0, 1.6134),  # 5
    (178.77, 17.18, None),
    (76.688, 14.2, 1.43387),
    (318.525, 1.03, None),
    (60.263, 6.0, 1.51633),
    (47.352, 22.04, None),  # 10
    (-1630.821, 4.0, 1.92286),
    (-301.81, 3.2, 1.65412),
    (149.471, 45.57, None),
    (INF, 8.36, None),
    (327.772, 2.18, 1.72047),  # 15
    (40.638, 10.87, 1.72916),
    (-927.465, 10.02, None),
    (103.249, 5.93, 1.84666),
    (-133.81, 1.71, 1.713),
    (45.777, 5.62, None),  # 20
    (-155.221, 1.67, 1.883),
    (121.068, 6.32, None),
    (137.098, 3.35, 1.7495),
    (-256.865, 5.53, None),
    (85.03, 7.34, 1.65412),  # 25
    (-133.787, 2.0, 1.92286),
    (-3193.452, 21.53, None),
    (INF, 2.2, 1.51633),
    (INF, 67.583365, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7948691B2/embodiment-1")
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
