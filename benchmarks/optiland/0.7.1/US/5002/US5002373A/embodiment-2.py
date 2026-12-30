"""Zoom lens, 11 elements, 39.5 to 101 mm, f/4.66 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.668, 18.236, 10.011522),
    2: (11.581, 9.829, 28.687434),
    3: (16.102, 3.607, 58.652079),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (415.3053, 1.65, 1.834),  # 1
        (29.3553, 1.1, None),
        (38.9038, 3.48, 1.60311),
        (208.7133, 0.2, None),
        (27.144, 5.1985, 1.55963),  # 5
        (-94.8389, d6, None),
        (-33.8343, 1.6, 1.7725),
        (21.994, 0.76, None),
        (28.9672, 2.51, 1.80518),
        (-216.423, 8.2083, None),  # 10
        (INF, 3.4987, None),
        (-264.1953, 2.764, 1.64769),
        (-37.384, 0.3, None),
        (33.3986, 3.9262, 1.61484),
        (-29.054, 1.06, None),  # 15
        (-21.2987, 1.539, 1.74),
        (28.9445, 0.8573, None),
        (41.9368, 4.2286, 1.60311),
        (-20.4237, d19, None),
        (-29.3671, 3.9353, 1.7847),  # 20
        (-17.6703, 1.6505, None),
        (-16.9018, 1.7821, 1.7725),
        (150.1884, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5002373A/embodiment-2")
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
