"""Zoom lens, 8 elements, 24.6 to 10.25 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (13.504, 3.2, 2.852468),
    2: (6.742, 13.695, 2.852305),
    3: (1.0, 17.408, 2.852316),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.367, 1.3, 1.84666),  # 1
        (18.677, 1.2, None),
        (21.798, 4.6, 1.713),
        (-103.356, d4, None),
        (-67.611, 1.0, 1.713),  # 5
        (9.766, 1.7, None),
        (9.581, 2.3, 1.84666),
        (11.184, d8, None),
        (INF, 1.5, None),
        (10.9, 3.5, 1.78831),  # 10
        (-53.032, 2.9, None),
        (-11.953, 4.3, 1.84666),
        (13.464, 0.8, None),
        (64.746, 3.1, 1.78831),
        (-13.641, 0.1, None),  # 15
        (12.387, 3.0, 1.78831),
        (52.57, 2.0, None),
        (INF, 8.6, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4984876A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
