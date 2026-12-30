"""Laser scanning lens, 8 elements, 50 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6328  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 22.713, None),  # 1
    (-31.047, 2.494, 1.51508),
    (76.304, 8.579, None),
    (-51.692, 3.739, 1.51508),
    (-38.767, 0.843, None),  # 5
    (196.465, 5.372, 1.74969),
    (-72.87, 11.684, None),
    (67.826, 7.319, 1.51508),
    (-256.797, 14.054, None),
    (112.614, 5.486, 1.74969),  # 10
    (-235.723, 6.599, None),
    (63.72, 4.772, 1.80094),
    (-450.816, 2.825, None),
    (-88.744, 3.522, 1.80094),
    (31.661, 2.989, None),  # 15
    (2140.319, 3.52, 1.80094),
    (-96.036, 27.341764, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4880299A/table-3")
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
