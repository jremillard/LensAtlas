"""Wide-angle zoom lens, 13 elements, 24 to 35 mm, f/3.5. Optiland 0.7.1.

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
    1: (13.33, 36.97644),
    2: (1.5, 47.81633),
}


def rows(d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (74.01, 6.0, 1.6031),  # 1
        (244.99, 0.2, None),
        (50.03, 1.5, 1.7725),
        (18.04, 12.0, None),
        (691.03, 1.5, 1.7545),  # 5
        (32.39, 3.5, None),
        (111.3, 4.0, 1.7106),
        (-93.67, 1.0, 1.6405),
        (70.1, 2.5, None),
        (32.38, 3.0, 1.7174),  # 10
        (64.64, d11, None),
        (75.56, 2.5, 1.5173),
        (-96.23, 0.1, None),
        (21.9, 3.36, 1.5173),
        (301.11, 0.1, None),  # 15
        (24.01, 2.0, 1.5173),
        (51.82, 5.29, None),
        (-52.25, 2.0, 1.8052),
        (-24.83, 0.8, 1.7569),
        (18.78, 2.03, None),  # 20
        (-69.23, 2.0, 1.5168),
        (-22.6, 0.1, None),
        (38.07, 2.3, 1.5168),
        (-55.97, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4447135A/embodiment-1")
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
