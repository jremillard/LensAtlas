"""Camera lens, 9 elements, 1 mm, f/3.5. Optiland 0.7.1.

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
    (1.3, 0.03, 1.65),  # 1
    (0.98, 0.01, None),
    (0.92, 0.03, 1.7),
    (0.465, 0.23, None),
    (0.7, 0.5, 1.8),  # 5
    (0.465, 0.04, None),
    (0.6, 0.15, 1.7),
    (-0.4, 0.03, 1.58),
    (3.0, 0.07, None),
    (2.37931, 0.0385, 1.46),  # 10
    (0.5, 0.4935, 1.69),
    (-0.35, 0.04, 1.85),
    (-0.7, 0.337, None),
    (-0.4, 0.08, 1.6),
    (-1.54183, 0.3285, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3833290A/example-2")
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
