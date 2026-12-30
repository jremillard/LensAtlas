"""Fisheye lens, 5 elements, 174 degrees, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.074  # no value depends on it

ROWS = [  # radius, thickness, index
    (11.505, 0.825, 1.77),  # 1
    (2.466, 1.678, None),
    (7.052, 0.5, 1.52),
    (2.33, 1.92, None),
    (3.878, 1.18, 1.84),  # 5
    (37.211, 1.137, None),
    (INF, 0.15, None),
    (3.886, 1.959, 1.786),
    (-2.775, 0.228, None),
    (-1.993, 0.325, 1.92),  # 10
    (-3.128, 0.803, None),
    (INF, 0.3, 1.516),
    (INF, 1.22732, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8254040B2/example-1")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
