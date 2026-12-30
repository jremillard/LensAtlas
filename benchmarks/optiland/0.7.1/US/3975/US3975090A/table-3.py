"""Camera lens, 9 elements, 28.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (54.6, 5.7, 1.487),  # 1
    (937.48, 0.3, None),
    (28.64, 2.8, 1.487),
    (11.392, 4.474, None),
    (28.64, 2.0, 1.517),  # 5
    (15.99, 13.502, None),
    (41.45, 3.2, 1.689),
    (840.7, 3.342, None),
    (-70.75, 2.164, 1.805),
    (106.03, 1.9, None),  # 10
    (-71.649, 4.549, 1.804),
    (-21.22, 4.098, None),
    (48.14, 2.7, 1.741),
    (35.43, 1.212, None),
    (53.96, 9.159, 1.639),  # 15
    (-20.43, 2.7, 1.805),
    (-44.19, 39.2, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3975090A/table-3")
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
