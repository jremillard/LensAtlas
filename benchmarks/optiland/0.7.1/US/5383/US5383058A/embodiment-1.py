"""Zoom lens, 9 elements, 200 to 400 mm. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d11, d14
    1: (44.15413, 33.7964, 30.66645, 159.486579),
    2: (68.83672, 9.11381, 101.04194, 89.111212),
    3: (74.38978, 3.56075, 150.90573, 39.247455),
}


def rows(d3, d8, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (105.5724, 6.0, 1.593189),  # 1
        (-60.2393, 2.5, 1.749501),
        (-168.7267, d3, None),
        (-116.6589, 3.5, 1.860741),
        (-44.6231, 1.6, 1.51823),  # 5
        (200.6085, 2.4, None),
        (-188.2477, 1.6, 1.6968),
        (50.9322, d8, None),
        (150.9884, 6.5, 1.620409),
        (-130.073, 3.0, 1.860741),  # 10
        (-265.82, d11, None),
        (193.7822, 8.0, 1.593189),
        (-81.7527, 3.0, 1.860741),
        (-121.7309, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5383058A/embodiment-1")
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
