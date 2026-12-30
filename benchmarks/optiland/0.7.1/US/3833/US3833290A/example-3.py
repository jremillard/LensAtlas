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
    (0.68, 0.06, 1.73),  # 1
    (1.0, 0.02, None),
    (1.0, 0.04, 1.7),
    (0.42, 0.4, None),
    (0.54, 0.2, 1.73),  # 5
    (0.42, 0.08, None),
    (1.0, 0.2, 1.79),
    (-0.42, 0.03, 1.65),
    (2.2, 0.07, None),
    (22.0, 0.05, 1.46),  # 10
    (0.6, 0.44, 1.67),
    (-0.42, 0.0325, 1.85),
    (-0.66, 0.43, None),
    (-0.44, 0.0155, 1.7),
    (-1.0, 0.3292, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3833290A/example-3")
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
