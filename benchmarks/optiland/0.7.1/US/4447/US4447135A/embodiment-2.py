"""Wide-angle zoom lens, 13 elements, 20 to 28 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d24
    1: (9.24, 36.33564),
    2: (1.0, 43.91195),
}


def rows(d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (49.83, 7.0, 1.6031),  # 1
        (146.93, 0.2, None),
        (36.34, 1.5, 1.7725),
        (14.78, 12.0, None),
        (691.03, 1.5, 1.7545),  # 5
        (22.5, 3.5, None),
        (-1130.81, 2.0, 1.7106),
        (-100.57, 1.0, 1.6405),
        (75.01, 0.15, None),
        (25.69, 3.0, 1.7174),  # 10
        (98.99, d11, None),
        (221.86, 1.5, 1.5176),
        (-76.93, 0.1, None),
        (29.4, 2.0, 1.5176),
        (854.04, 0.1, None),  # 15
        (17.24, 2.0, 1.5176),
        (103.13, 3.29, None),
        (-27.45, 2.0, 1.8052),
        (-25.61, 0.8, 1.7569),
        (20.55, 2.03, None),  # 20
        (-112.1, 1.5, 1.5168),
        (-21.36, 0.1, None),
        (73.05, 2.55, 1.5168),
        (-19.53, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4447135A/embodiment-2")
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
