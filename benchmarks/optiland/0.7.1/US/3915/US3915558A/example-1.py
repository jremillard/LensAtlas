"""Camera lens, 9 elements, 1 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (6.0, 0.081, 1.62),  # 1
    (10.0, 0.029, None),
    (36.0, 0.045, 1.57),
    (0.92, 0.32, None),
    (1.4, 0.08, 1.508),  # 5
    (0.92, 0.358, None),
    (1.4, 0.282, 1.713),
    (-1.96, 0.01, None),
    (0.8, 0.24, 1.713),
    (0.8, 0.24, None),  # 10
    (-6.0, 0.075, 1.508),
    (1.5, 0.11, None),
    (-1.5, 0.035, 1.847),
    (0.92, 0.24, 1.788),
    (-0.92, 0.001, None),  # 15
    (-36.0, 0.095, 1.788),
    (-1.65985, 0.9931, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3915558A/example-1")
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
