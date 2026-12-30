"""Zoom lens, 7 elements, 36 to 68.5 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14
    1: (35.706, 46.616917),
    2: (0.052, 68.7681),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (47.226, 2.1, 1.6228),  # 1
        (22.7022, 7.878, None),
        (-456.3736, 2.0, 1.6228),
        (40.3657, 3.944, None),
        (35.5408, 4.17, 1.72342),  # 5
        (104.6907, d6, None),
        (52.7644, 6.343, 1.6583),
        (-102.0611, 2.009, None),
        (26.2833, 3.63, 1.6583),
        (107.5007, 3.93, None),  # 10
        (-73.0658, 6.64, 1.80518),
        (25.2538, 3.394, None),
        (318.6274, 3.282, 1.64769),
        (-28.9424, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4452512A/embodiment-6")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
