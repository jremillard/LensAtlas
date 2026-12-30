"""Miniature camera lens of spherical glass lenses, 1.38 mm, f/3, 90 degrees, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 0.069  # no value depends on it
DISTANCE = 10.0  # of the object

ROWS = [  # radius, thickness, index
    (-1.35, 0.78, 1.6889),  # 1
    (INF, 1.02, 1.8061),
    (-1.49, 0.15, None),
    (1.72, 1.19, 1.5254),
    (-1.24, 0.85, 1.5839),  # 5
    (INF, 0.16, None),
    (INF, 0.5, 1.5163),
    (INF, 0.5, 1.5163),
    (INF, 0.03, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6903883B2/embodiment-7")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
