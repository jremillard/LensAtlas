"""Relay lens at magnification 1 for a projector with three liquid crystal panels. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 30.0  # of the object

ROWS = [  # radius, thickness, index
    (INF, 55.0, 1.517),  # 1
    (INF, 32.2803, None),
    (119.0363, 20.0, 1.713),
    (-86.9036, 7.1797, None),
    (-58.2382, 10.0, 1.648),  # 5
    (89.418, 33.14, None),
    (-663.4999, 23.5, 1.713),
    (-66.8152, 1.0, None),
    (85.3654, 15.0, 1.713),
    (162.9981, 19.4, None),  # 10
    (-106.1404, 7.0, 1.689),
    (848.8993, 70.0, None),
    (INF, 70.0, None),
    (-848.8993, 7.0, 1.689),
    (106.1404, 19.4, None),  # 15
    (-162.9981, 15.0, 1.713),
    (-85.3654, 1.0, None),
    (66.8152, 23.5, 1.713),
    (663.4999, 33.14, None),
    (-89.418, 10.0, 1.648),  # 20
    (58.2382, 7.1797, None),
    (86.9036, 20.0, 1.713),
    (-119.0363, 32.2803, None),
    (INF, 55.0, 1.517),
    (INF, 30.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5597222A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
