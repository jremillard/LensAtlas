"""Zoom lens, 7 elements, 10 to 20 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d22
    1: (0.6, 0.8, 10.982, 0.06701672),
    2: (5.783, 1.26, 5.338, 0.06730012),
    3: (10.282, 0.8, 1.3, 0.06700651),
}


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (24.884, 3.2, 1.6968),  # 1
        (INF, d2, None),
        (INF, 0.9, 1.6968),
        (10.034, 2.1, None),
        (-28.6323, 0.9, 1.6968),  # 5
        (38.4081, d6, None),
        (23.7772, 1.7, 1.84666),
        (INF, d8, None),
        (INF, 1.5, None),
        (10.9097, 2.3, 1.7725),  # 10
        (-16.5304, 0.25, None),
        (-10.1448, 3.0035, 1.84666),
        (10.1448, 0.6923, None),
        (20.7425, 2.5, 1.85026),
        (-9.7364, 4.0, None),  # 15
        (INF, 9.4, 1.51633),
        (INF, 5.1, 1.54771),
        (INF, 0.9, None),
        (INF, 0.7, 1.51633),
        (INF, 0.31, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911540A/embodiment-4")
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
