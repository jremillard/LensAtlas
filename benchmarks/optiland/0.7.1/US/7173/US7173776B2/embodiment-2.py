"""Fisheye lens, 10 elements, 2.91 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.15  # no value depends on it

ROWS = [  # radius, thickness, index
    (35.849, 1.8, 1.51633),  # 1
    (16.16, 4.04, None),
    (24.213, 1.2, 1.7725),
    (10.957, 3.28, None),
    (17.758, 1.0, 1.7725),  # 5
    (8.0, 4.22, None),
    (292.6, 6.59, 1.69895),
    (-8.58, 1.18, 1.72916),
    (9.68, 0.93, None),
    (24.33, 7.14, 1.7552),  # 10
    (-24.33, 8.22, None),
    (517.0, 1.02, 1.84666),
    (10.248, 3.87, 1.72916),
    (-19.92, 0.1, None),
    (26.416, 3.61, 1.48749),  # 15
    (-26.416, 1.49, None),
    (14.0, 3.46, 1.48749),
    (-298.345, 8.85, None),
    (INF, 1.75, 1.51633),
    (INF, -0.005946, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173776B2/embodiment-2")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[17:-1])
print(json.dumps(out))
