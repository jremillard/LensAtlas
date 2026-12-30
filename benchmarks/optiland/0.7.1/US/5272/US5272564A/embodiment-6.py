"""Zoom lens, 13 elements, 100 to 299.699 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (2.582, 38.097, 19.984, 59.832765),
    2: (40.076, 19.307, 1.28, 59.833246),
    3: (52.574, 0.516, 7.573, 59.831289),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (99.5, 8.5, 1.48749),  # 1
        (-7719.42, 14.321, None),
        (78.0, 3.0, 1.80384),
        (52.3, 12.3, 1.48749),
        (731.524, 2.003, None),  # 5
        (6200.0, 3.0, 1.7495),
        (279.087, d7, None),
        (-740.0, 2.4, 1.65844),
        (43.7, 11.6, None),
        (-53.0, 2.4, 1.6968),  # 10
        (51.5, 3.4, 1.80518),
        (-441.353, d12, None),
        (134.0, 5.8, 1.5186),
        (-34.222, 2.5, 1.80384),
        (-58.775, d15, None),  # 15
        (47.4, 4.8, 1.48749),
        (-147.0, 5.8, None),
        (-144.987, 3.0, 1.7552),
        (1615.775, 42.5, None),
        (119.438, 4.0, 1.62004),  # 20
        (-432.036, 4.2, None),
        (-34.75, 3.0, 1.6968),
        (-75.912, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-6")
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
