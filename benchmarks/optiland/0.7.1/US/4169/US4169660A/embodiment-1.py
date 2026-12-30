"""Zoom lens, 9 elements, 100 to 190.975 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (91.3324, 121.034432),
    2: (39.3014, 146.855142),
    3: (0.2804, 183.845257),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (222.515, 22.8, 1.60311),  # 1
        (-1136.472, 1.9, None),
        (6006.076, 4.2, 1.6968),
        (66.208, 18.9, None),
        (638.292, 4.2, 1.713),  # 5
        (157.237, 15.8, None),
        (102.236, 10.8, 1.74077),
        (198.108, d8, None),
        (183.442, 12.5, 1.52),
        (-619.365, 0.3, None),  # 10
        (81.072, 13.6, 1.52),
        (919.732, 0.3, None),
        (56.898, 12.5, 1.52),
        (97.45, 10.8, None),
        (1417.995, 4.2, 1.80518),  # 15
        (49.4, 14.4, None),
        (193.094, 10.5, 1.64831),
        (-126.146, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4169660A/embodiment-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
