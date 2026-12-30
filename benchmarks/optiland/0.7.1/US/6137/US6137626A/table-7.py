"""Oil immersion condenser for polarizing microscopes, NA 1.3, with rectifier, Table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.5  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 4.0, 1.80518),  # 1
    (37.86, 0.5, None),
    (37.86, 8.0, 1.80518),
    (INF, 6.0, None),
    (INF, 4.0, 1.51633),  # 5
    (38.63, 0.5, None),
    (38.63, 8.0, 1.51633),
    (INF, 8.4, None),
    (43.66, 9.0, 1.56873),
    (-21.71, 1.9, 1.78472),  # 10
    (-61.47, 0.3, None),
    (12.79, 6.4, 1.58913),
    (24.9, 0.3, None),
    (7.07, 8.0, 1.62041),
    (-34.01, 1.1, 1.72825),  # 15
    (INF, 0.5, 1.515),
    (INF, 1.2, 1.5233),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6137626A/table-7")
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
out["image"] = focus(lens)
print(json.dumps(out))
