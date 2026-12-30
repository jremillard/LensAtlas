"""Laser scanning lens, 7 elements, 247.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 1.064  # um
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (-212.4, 4.0, 1.51051),  # 1
    (100.42, 7.5, None),
    (-1390.0, 9.0, 1.5662),
    (-92.77, 0.5, None),
    (99.265, 25.0, 1.53546),  # 5
    (96.5, 28.0, None),
    (-51.909, 19.1, 1.77442),
    (-64.66, 2.5, None),
    (294.15, 30.0, 1.49339),
    (-118.3, 0.4, None),  # 10
    (-435.938, 4.0, 1.77442),
    (274.848, 13.8, None),
    (1411.027, 25.0, 1.49339),
    (-155.43, 304.409498, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4396254A/embodiment-1")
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
