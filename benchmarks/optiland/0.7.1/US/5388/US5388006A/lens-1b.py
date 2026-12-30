"""Telephoto lens, 9 elements, 400 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (145.575, 17.5, 1.48747),  # 1
    (-253.984, 22.34, None),
    (-171.552, 7.0, 1.61669),
    (342.012, 1.4, None),
    (145.575, 8.0, 1.48747),  # 5
    (622.693, 104.0, None),
    (92.9047, 9.5, 1.55994),
    (-82.6577, 4.0, 1.6903),
    (-611.6719, 7.55, None),
    (159.1559, 3.5, 1.79226),  # 10
    (65.7577, 3.9, None),
    (100.7296, 6.5, 1.65222),
    (-100.4105, 6.9788, None),
    (-79.9348, 2.89, 1.79226),
    (77.2956, 5.0, None),  # 15
    (INF, 3.93, None),
    (69.6362, 4.5, 1.76847),
    (97.1586, 118.23, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5388006A/lens-1b")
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
