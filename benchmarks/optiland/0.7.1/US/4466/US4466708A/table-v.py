"""Zoom lens, 11 elements, 71 to 197.97 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (1.5, 66.39, 39.7988),
    2: (15.96, 33.69, 38.1872),
    3: (21.07, 1.5, 35.77357),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (81.68, 3.5, 1.805),  # 1
        (42.51, 9.5, 1.658),
        (-676.67, 0.35, None),
        (77.45, 6.6, 1.487),
        (1302.78, d5, None),  # 5
        (-470.54, 2.0, 1.743),
        (47.24, 4.8, None),
        (-80.37, 2.0, 1.743),
        (28.12, 5.0, 1.805),
        (186.79, d10, None),  # 10
        (60.07, 3.5, 1.487),
        (-184.06, 0.2, None),
        (34.35, 6.5, 1.487),
        (-75.82, 1.5, 1.728),
        (192.84, 48.78, None),  # 15
        (-19.45, 2.0, 1.806),
        (-42.98, 0.3, None),
        (186.54, 4.0, 1.717),
        (-75.15, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4466708A/table-v")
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
