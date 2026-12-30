"""Fisheye lens, 7 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.3002, 0.1308, 1.713),  # 1
    (0.8749, 0.5754, None),
    (2.5251, 0.0981, 1.618),
    (0.7493, 0.3269, None),
    (1.5718, 0.425, 1.59551),  # 5
    (-0.9368, 0.0981, 1.618),
    (-5.1408, 0.2864, None),
    (INF, 0.0915, 1.5186),
    (INF, 0.1961, None),
    (-4.9875, 0.3269, 1.497),  # 10
    (-0.9931, 0.0065, None),
    (3.8522, 0.2942, 1.48749),
    (-0.8112, 0.0915, 1.80518),
    (-1.7327, 2.391368, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256373A/embodiment-3")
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
