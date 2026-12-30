"""Fisheye lens, 8 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.7033, 0.1305, 1.713),  # 1
    (0.8146, 0.5754, None),
    (2.3433, 0.0979, 1.62041),
    (0.7204, 0.3269, None),
    (1.4258, 0.251, 1.71736),  # 5
    (-8.7833, 0.0063, None),
    (2.8016, 0.1632, 1.59551),
    (-3.3885, 0.0653, 1.744),
    (2.8217, 0.1305, None),
    (INF, 0.0916, 1.5186),  # 10
    (INF, 0.1958, None),
    (-4.4012, 0.3269, 1.497),
    (-0.9403, 0.0063, None),
    (3.7044, 0.2943, 1.48749),
    (-0.7556, 0.0916, 1.84666),  # 15
    (-1.4548, 2.324585, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-1")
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
