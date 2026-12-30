"""Scan lens for a laser printer on film, 54.03 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-31.0214, 4.183, 1.51509),  # 1
    (-104.555, 4.983, None),
    (-50.6343, 8.949, 1.79884),
    (-40.9417, 0.15, None),
    (534.535, 7.25, 1.79884),  # 5
    (-121.489, 0.2, None),
    (99.5818, 7.25, 1.79884),
    (267.602, 0.177, None),
    (40.0994, 21.1, 1.79884),
    (26.8715, 14.055, None),  # 10
    (59.0334, 11.526, 1.79884),
    (151.299, 24.581, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633736A/example-7")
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
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
