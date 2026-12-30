"""Infrared fisheye lens that sees 270 degrees, f/1, 8 to 12 um. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

ROWS = [  # radius, thickness, index
    (48.513, 1.403, 4.00431),  # 1
    (28.536, 73.303, None),
    (247.086, 1.684, 4.00431),
    (-333.311, 2.987, None),
    (-25.535, 1.684, 4.00431),  # 5
    (-36.016, 23.728, None),
    (-1269.995, 1.964, 4.00431),
    (-100.611, 0.056, None),
    (21.206, 1.964, 4.00431),
    (25.32, 3.384, None),  # 10
    (INF, 16.286, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5502592A/table-v")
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
