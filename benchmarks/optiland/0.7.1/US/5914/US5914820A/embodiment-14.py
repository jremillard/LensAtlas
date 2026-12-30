"""Zoom lens, 12 elements, 55 to 82.5 mm, f/2.5 to 2.95. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d22
    1: (2.0, 23.612, 12.65633),
    2: (20.893, 10.177, 12.65556),
    3: (37.086, 2.5, 12.65536),
}


def rows(d6, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (1276.194, 4.0, 1.5168),  # 1
        (48.518, 9.0, None),
        (-1827.252, 4.0, 1.5168),
        (252.429, 1.0, None),
        (59.903, 6.5, 1.80518),  # 5
        (83.14, d6, None),
        (142.301, 6.0, 1.6968),
        (-125.949, 0.5, None),
        (143.769, 9.0, 1.6968),
        (-47.833, 3.0, 1.7552),  # 10
        (-643.803, d11, None),
        (33.1, 8.0, 1.84666),
        (33.554, 8.0, None),
        (-146.016, 4.0, 1.6815),
        (43.148, 15.0, None),  # 15
        (493.14, 4.0, 1.80518),
        (85.96, 15.0, 1.6968),
        (-71.017, 0.5, None),
        (93.48, 12.0, 1.6968),
        (-271.857, 5.0, None),  # 20
        (INF, 40.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-14")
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
