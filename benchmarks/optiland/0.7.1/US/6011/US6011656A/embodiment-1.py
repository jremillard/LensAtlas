"""Wide zoom projection lens, 43 to 58 mm, F/2.5 to F/3. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d15
    1: (23.668, 4.0, 11.371),
    2: (8.08, 25.32, 5.64),
}


def rows(d6, d11, d15):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (103.5, 2.15, 1.700293),  # 1
        (37.84, 9.69, None),
        (INF, 1.95, 1.519036),
        (73.42, 0.3, None),
        (50.13, 3.4, 1.769709),  # 5
        (63.14, d6, None),
        (360.95, 4.55, 1.700293),
        (-123.43, 35.88, None),
        (60.6, 1.5, 1.85647),
        (44.48, 5.52, 1.489414),  # 10
        (-78.69, d11, None),
        (32.82, 10.92, 1.85647),
        (25.94, 12.61, None),
        (-35.5, 1.4, 1.534743),
        (317.16, d15, None),  # 15
        (-158.15, 1.56, 1.813893),
        (88.93, 10.55, 1.489414),
        (-49.29, 0.3, None),
        (204.57, 7.51, 1.700293),
        (-96.21, 0.3, None),  # 20
        (84.12, 7.52, 1.700293),
        (-643.38, 8.0, None),
        (INF, 40.0, 1.519039),
        (INF, 10.0, None),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011656A/embodiment-1")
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
