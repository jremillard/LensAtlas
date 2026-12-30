"""Fisheye lens, 11 elements, 1 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (13.705, 1.29, 1.78192),  # 1
    (4.879, 2.11, None),
    (8.257, 0.59, 1.78479),
    (3.907, 2.35, None),
    (-16.035, 0.53, 1.72813),  # 5
    (4.429, 2.13, None),
    (7.654, 1.82, 1.77137),
    (-14.189, 0.08, None),
    (12.286, 0.43, 1.58108),
    (4.274, 2.9, None),  # 10
    (5.081, 0.78, 1.51565),
    (3.146, 0.23, None),
    (5.219, 0.95, 1.58103),
    (-19.805, 0.76, None),
    (INF, 1.35, None),  # 15
    (6.35, 1.22, 1.60835),
    (-5.254, 0.04, None),
    (-9.325, 0.32, 1.83504),
    (4.554, 0.25, None),
    (12.709, 1.14, 1.68388),  # 20
    (-8.445, 0.04, None),
    (4.413, 1.09, 1.68642),
    (167.973, 0.0, None),
    (INF, 1.12, 1.5168),
    (INF, 2.889761, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046458B2/embodiment-1-lens-table-2")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
print(json.dumps(out))
