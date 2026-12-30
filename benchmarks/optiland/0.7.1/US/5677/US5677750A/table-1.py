"""Human eye with an eyeglass lens for a short-sighted eye, 3 diopters. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.87  # no value depends on it

ROWS = [  # radius, thickness, index
    (148.23116, 1.3, 1.595),  # 1
    (84.67343, 12.0, None),
    (7.7, 0.5, 1.376),
    (6.8, 2.5, 1.336),
    (INF, 0.6, 1.336),  # 5
    (10.0, 0.546, 1.386),
    (7.911, 2.419, 1.406),
    (-5.76, 0.635, 1.386),
    (-6.0, 18.36408, 1.336),
    (-12.56408, 0.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5677750A/table-1")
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
