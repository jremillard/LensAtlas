"""Zoom lens, 13 elements, 24 to 50 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d11, d24
    1: (1.66, 59.4964),
    2: (11.96, 47.61587),
    3: (27.93, 38.32362),
}


def rows(d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (94.69, 6.0, 1.6),  # 1
        (417.7, 0.2, None),
        (73.24, 1.5, 1.7435),
        (21.13, 7.5, None),
        (148.3, 1.5, 1.7435),  # 5
        (32.7, 3.5, None),
        (129.8, 4.0, 1.7106),
        (-86.7, 1.0, 1.6385),
        (66.78, 2.5, None),
        (33.47, 3.0, 1.7174),  # 10
        (78.98, d11, None),
        (53.95, 2.5, 1.5168),
        (-159.9, 0.1, None),
        (19.8, 3.36, 1.5168),
        (136.34, 0.1, None),  # 15
        (22.44, 2.0, 1.5168),
        (32.82, 4.5, None),
        (-61.82, 2.0, 1.8052),
        (-24.57, 0.8, 1.7569),
        (18.24, 2.19, None),  # 20
        (-57.47, 2.0, 1.5168),
        (-20.76, 0.1, None),
        (38.02, 2.3, 1.6),
        (-375.8, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4147410A/embodiment-1")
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
