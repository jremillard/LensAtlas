"""Telephoto lens, 6 elements, 135 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (43.0, 58.25065),
    2: (18.4431, 82.807599),
}


def rows(d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (65.175, 12.5, 1.72),  # 1
        (672.339, 0.2, None),
        (52.487, 8.5, 1.6935),
        (124.028, 2.6, None),
        (292.492, 9.451, 1.71736),  # 5
        (32.828, d6, None),
        (-43.586, 2.5, 1.61293),
        (188.553, 9.791, None),
        (525.022, 6.2, 1.6935),
        (-55.564, 0.2, None),  # 10
        (112.917, 5.0, 1.6935),
        (-614.486, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4812027A/embodiment-3")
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
