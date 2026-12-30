"""Fisheye lens, 11 elements, 1 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.78, 1.96, 1.84988),  # 1
    (6.88, 3.25, None),
    (12.003, 0.91, 1.84982),
    (5.161, 3.61, None),
    (-27.302, 1.03, 1.85054),  # 5
    (5.513, 3.27, 1.8488),
    (-18.439, 0.12, None),
    (13.757, 0.9, 1.78793),
    (4.888, 6.45, None),
    (9.131, 2.39, 1.49999),  # 10
    (-8.328, 0.22, None),
    (-13.778, 0.63, 1.84995),
    (5.69, 0.96, None),
    (8.213, 1.79, 1.59991),
    (-10.048, 1.84, None),  # 15
    (INF, 2.62, None),
    (21.168, 0.66, 1.84994),
    (5.51, 2.78, 1.57613),
    (-11.98, 0.1, None),
    (6.968, 1.61, 1.73001),  # 20
    (-82.089, 2.72, None),
    (INF, 3.5, 1.5168),
    (INF, 1.105363, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046458B2/embodiment-1-lens-table-3")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[20:-1])
print(json.dumps(out))
