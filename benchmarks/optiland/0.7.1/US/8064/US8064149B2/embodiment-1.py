"""Fisheye lens for day and night, 7 elements, 190 degrees, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.076  # no value depends on it

ROWS = [  # radius, thickness, index
    (36.793, 6.806, 1.8346),  # 1
    (5.801, 3.26, None),
    (-52.565, 1.196, 1.8346),
    (5.511, 3.743, None),
    (-151.239, 6.159, 1.7845),  # 5
    (-9.068, 6.657, None),
    (INF, 0.2, None),
    (6.509, 1.387, 1.5813),
    (-4.943, 0.185, None),
    (-3.771, 0.987, 1.8049),  # 10
    (7.223, 0.193, None),
    (15.973, 1.686, 1.6179),
    (-3.94, 0.197, None),
    (12.913, 1.368, 1.6179),
    (-17.252, 1.981, None),  # 15
    (INF, 3.0, 1.5167),
    (INF, 1.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8064149B2/embodiment-1")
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
