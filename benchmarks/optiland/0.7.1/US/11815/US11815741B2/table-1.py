"""Camera lens, 8 elements, not given mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.31  # no value depends on it

ROWS = [  # radius, thickness, index
    (12.0, 0.9093, 1.772),  # 1
    (5.1925, 2.9845, None),
    (-7.8568, 1.5, 1.534),
    (-7.4973, 0.66, None),
    (-5.0526, 2.4164, 1.64),  # 5
    (-8.9647, 0.2, None),
    (14.3363, 2.9, 1.772),
    (-15.0, 1.7, None),
    (INF, 3.876, None),
    (8.7221, 2.8, 1.534),  # 10
    (-8.5043, 0.2, None),
    (-5.5859, 0.65, 1.64),
    (16.6008, 0.2, None),
    (5.7327, 1.7056, 1.534),
    (17.4935, 1.031, None),  # 15
    (4.7268, 1.5433, 1.534),
    (4.7723, 1.0201, None),
    (INF, 0.4, 1.517),
    (INF, 1.3, None),
    (INF, 0.4, 1.517),  # 20
    (INF, 0.1007, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11815741B2/table-1")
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
