"""Camera lens, 8 elements, not given mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.32  # no value depends on it

ROWS = [  # radius, thickness, index
    (12.0, 0.85, 1.772),  # 1
    (6.0, 2.2657, None),
    (-3.0, 0.8521, 1.534),
    (-5.9505, 0.4668, None),
    (39.99, 0.7925, 1.64),  # 5
    (33.6101, 0.2, None),
    (10.0026, 2.7, 1.772),
    (-14.1963, 0.7, None),
    (INF, 1.8, None),
    (6.8415, 3.2591, 1.534),  # 10
    (-6.8622, 0.2, None),
    (-5.2588, 0.5, 1.64),
    (16.7391, 0.807, None),
    (9.9922, 2.8, 1.535),
    (-5.2009, 0.5023, None),  # 15
    (8.972, 1.3045, 1.534),
    (3.2715, 0.8, None),
    (INF, 0.4, 1.517),
    (INF, 1.3, None),
    (INF, 0.4, 1.517),  # 20
    (INF, 0.098, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11815741B2/table-2")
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
