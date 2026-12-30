"""Objective of a disposable endoscope, seven plastic lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.19  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.493795),  # 1
    (3.1554, 6.463, None),
    (499.44, 0.787, 1.59501),
    (20.0274, 0.127, None),
    (18.7848, 2.54, 1.493795),  # 5
    (-6.5809, 0.127, None),
    (9.3673, 2.54, 1.493795),
    (-4.3228, 0.127, None),
    (-4.1407, 0.787, 1.590081),
    (-17.0259, 0.254, None),  # 10
    (17.0259, 0.787, 1.590081),
    (4.1407, 0.127, None),
    (4.3228, 2.54, 1.493795),
    (-9.3673, 6.129, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5539971A/table-5")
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
