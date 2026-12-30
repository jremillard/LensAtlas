"""Zoom projection lens with light entering at the stop, 77-55 mm, F/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it
DISTANCE = 3000.0  # of the object

POSITIONS = {  # d6, d13, d18
    1: (6.75, 17.0, 4.0),
    2: (48.68, 4.76, 5.0),
}


def rows(d6, d13, d18):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (154.1673, 4.0, 1.6968),  # 1
        (67.1944, 13.0, None),
        (234.1997, 4.0, 1.6968),
        (105.23, 19.0, None),
        (-82.316, 9.0, 1.70055),  # 5
        (-85.6898, d6, None),
        (-80.9363, 4.0, 1.84666),
        (-499.478, 10.0, 1.62041),
        (-84.7652, 0.3, None),
        (174.3083, 12.0, 1.6968),  # 10
        (-147.1164, 0.3, None),
        (73.798, 10.0, 1.6968),
        (332.9881, d13, None),
        (-284.6594, 6.0, 1.51823),
        (130.8368, 3.0, None),  # 15
        (55.6344, 8.0, 1.77551),
        (-503.289, 3.0, 1.5168),
        (37.5399, d18, None),
        (INF, 40.0, None),
        (-34.7289, 4.0, 1.80518),  # 20
        (100.3798, 16.0, 1.62041),
        (-49.8925, 0.3, None),
        (394.3544, 9.0, 1.62041),
        (-107.4446, 0.3, None),
        (76.4736, 10.0, 1.62041),  # 25
        (INF, 39.2, 1.5168),
        (INF, 13.57, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188524B1/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
print(json.dumps(out))
