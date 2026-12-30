"""Fisheye lens, 10 elements, 2.8 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.14  # no value depends on it

ROWS = [  # radius, thickness, index
    (30.807, 1.8, 1.51633),  # 1
    (14.967, 4.06, None),
    (21.174, 1.2, 1.7725),
    (9.752, 3.63, None),
    (19.668, 1.0, 1.7725),  # 5
    (7.861, 3.58, None),
    (-8095.035, 6.16, 1.69895),
    (-9.157, 1.0, 1.72916),
    (9.229, 0.96, None),
    (24.214, 5.63, 1.7552),  # 10
    (-17.585, 7.72, None),
    (-211.945, 2.44, 1.84666),
    (10.159, 4.07, 1.72916),
    (-16.837, 0.1, None),
    (29.479, 3.35, 1.48749),  # 15
    (-29.18, 0.13, None),
    (14.436, 3.68, 1.48749),
    (-106.24, 8.85, None),
    (INF, 1.75, 1.51633),
    (INF, -0.006382, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7173776B2/embodiment-4")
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
