"""US4452513A/embodiment-1: zoom lens, 13 elements, 80 to 195.2 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d14, s14, d22
    1: (80, 4, 3.034, 30.972, 16.708, 15.208, 41.3657),
    2: (195.2, 4, 43.15, 1.366, 6.198, 4.698, 41.3667),
}


def rows(d5, d11, d14, s14, d22):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (109.097, 1.7, (1.80518, 25.4)),  # 1
        (62.65, 8.1, (1.62041, 60.3)),
        (-716, 0.1, None),
        (134.056, 4.0, (1.5168, 64.1)),
        (603.844, d5, None),  # 5
        (-300, 1.0, (1.78797, 47.5)),
        (55, 6.1, (1.7552, 27.6)),
        (-40, 0.9, (1.58144, 40.8)),
        (56.331, 4.1, None),
        (-44.35, 1.1, (1.58913, 61.2)),  # 10
        (177.834, d11, None),
        (155, 5.5, (1.62041, 60.3)),
        (-31.792, 0.9, (1.7552, 27.6)),
        (-68.917, s14, None),
        (INF, d14 - s14, None),  # 15: stop
        (41.667, 5.3, (1.67025, 57.6)),
        (217.9, 2.0, None),
        (-692.473, 2.0, (1.79504, 28.6)),
        (299.735, 53.4, None),
        (-23.344, 2.4, (1.79668, 45.5)),  # 20
        (-36.254, 0.2, None),
        (72, 5.3, (1.58267, 46.5)),
        (-334.14, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4452513A/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
