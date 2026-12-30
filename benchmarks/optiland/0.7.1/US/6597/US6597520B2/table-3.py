"""Panorama lens with two mirrors inside glass, for a 1/2" chip, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.072  # no value depends on it

ROWS = [  # radius, thickness, index
    (19.37475, 2.26662, 1.883),  # 1
    (INF, 4.912728, 1.883),
    (12.808952, -4.912728, "mirror"),
    (-4.358388, -3.580382, 1.49176),
    (299.451974, 3.580382, "mirror"),  # 5
    (-4.358388, 4.912728, 1.883),
    (12.808952, 0.430101, None),
    (4.19511, 0.75, 1.59048),
    (-7.113288, 0.441961, None),
    (1.557779, 0.73, 1.7432),  # 10
    (-2.669135, 0.28, 1.80518),
    (2.298896, 0.075351, None),
    (INF, 1.314989, None),
    (-0.780919, 0.652154, 1.49176),
    (-1.414348, 0.95124, None),  # 15
    (INF, 1.0, 1.5168),
    (INF, 0.5, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597520B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
