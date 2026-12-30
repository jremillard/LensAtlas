"""Zoom lens, 9 elements, 76.5 to 147 mm, f/4.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8, d14, d17
    1: (4.5, 21.304, 15.631, 37.121293),
    2: (16.948, 14.172, 10.315, 49.571435),
    3: (37.935, 2.0, 1.5, 70.560566),
}


def rows(d4, d8, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (56.744, 1.8, 1.80518),  # 1
        (39.075, 1.0, None),
        (40.214, 4.5, 1.6968),
        (408.048, d4, None),
        (-47.181, 1.4, 1.5168),  # 5
        (47.901, 0.719, None),
        (57.197, 2.2, 1.80518),
        (165.966, d8, None),
        (71.878, 1.2, 1.84666),
        (28.332, 0.6, None),  # 10
        (29.805, 4.8, 1.62299),
        (-47.329, 0.12, None),
        (58.561, 3.0, 1.62041),
        (-6894.643, d14, None),
        (-122.813, 3.3, 1.7552),  # 15
        (-27.557, 1.8, 1.689),
        (37.534, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4673258A/embodiment-2")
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
