"""Zoom lens, 13 elements, 9.25 to 52.5 mm, f/1.65 to 2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.0, 19.534, 5.528, 10.903636),
    2: (12.891, 6.71, 6.461, 10.903426),
    3: (19.962, 4.6, 1.5, 10.904076),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (111.11111, 1.3, 1.80518),  # 1
        (34.48986, 4.8, 1.5168),
        (-62.08512, 0.1, None),
        (25.48095, 3.0, 1.713),
        (74.57397, d5, None),  # 5
        (82.37049, 0.9, 1.7725),
        (12.36447, 2.8, None),
        (-14.74083, 0.8, 1.713),
        (13.77726, 2.8, 1.80518),
        (-67.4337, d10, None),  # 10
        (-25.54968, 0.9, 1.805),
        (1659.35101, d12, None),
        (68.25202, 4.0, 1.7725),
        (-27.14722, 0.2, None),
        (INF, 5.0, 1.5168),  # 15
        (INF, 1.5, None),
        (INF, 2.0, None),
        (26.02677, 3.8, 1.713),
        (-87.96916, 2.1, None),
        (-17.9375, 0.8, 1.80741),  # 20
        (-154.14971, 8.01, None),
        (72.77422, 4.0, 1.6935),
        (-24.53085, 0.48, None),
        (38.36134, 0.8, 1.80518),
        (12.22151, 3.14, None),  # 25
        (16.71555, 3.8, 1.72),
        (-92.99169, 5.14, None),
        (INF, 5.5, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824226A/embodiment-1")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
