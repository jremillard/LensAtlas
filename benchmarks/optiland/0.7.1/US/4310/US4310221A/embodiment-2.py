"""Zoom lens, 6 elements, 92.362 to 100 mm, f/2.8. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10
    1: (6.5, 62.67648),
    2: (11.5, 42.60337),
}


def rows(d5, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (37.82, 6.0, 1.58913),  # 1
        (125.11, 0.15, None),
        (45.747, 7.3, 1.7725),
        (-96.308, 2.0, 1.6727),
        (76.176, d5, None),  # 5
        (-141.85, 1.5, 1.757),
        (27.72, 14.31, None),
        (122.93, 1.5, 1.7352),
        (29.454, 7.5, 1.7725),
        (-86.789, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310221A/embodiment-2")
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
print(json.dumps(out))
