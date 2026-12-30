"""Zoom projection lens for liquid crystal projectors, 49.77 mm setting, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4300.0  # of the object

ROWS = [  # radius, thickness, index
    (183.12, 5.11, 1.806),  # 1
    (-1022.77, 2.31, None),
    (126.24, 2.4, 1.806),
    (31.25, 9.83, None),
    (29.88, 4.31, 1.80554),  # 5
    (34.58, 17.92, None),
    (-66.96, 2.0, 1.5953),
    (38.61, 0.75, None),
    (44.24, 6.09, 1.8055),
    (-282.39, 38.09, None),  # 10
    (63.16, 4.18, 1.66524),
    (-165.95, 34.27, None),
    (-34.49, 6.68, 1.76107),
    (146.96, 7.73, 1.63022),
    (-56.93, 8.95, None),  # 15
    (678.37, 2.2, 1.80529),
    (93.77, 4.01, None),
    (-2417.1, 6.61, 1.54296),
    (-69.84, 0.2, None),
    (88.59, 9.51, 1.72492),  # 20
    (-142.63, 1.5, None),
    (INF, 45.0, 1.5168),
    (INF, 10.0, None),
    (INF, 35.0, 1.71736),
    (INF, 8.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417972B1/embodiment-1")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
print(json.dumps(out))
