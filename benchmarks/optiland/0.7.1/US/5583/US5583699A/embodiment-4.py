"""Zoom lens, 12 elements, 1 to 11.41 mm, f/1.85 to 1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d18, d23, d25
    1: (0.22, 5.52, 2.12, 1.02, 0.8700549),
    2: (3.28, 2.47, 1.43, 1.72, 0.8635204),
    3: (5.31, 0.44, 1.83, 1.31, 0.8645955),
}


def rows(d7, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (23.113, 0.3061, 1.84666),  # 1
        (7.736, 1.1641, 1.51633),
        (83.1025, 0.0408, None),
        (17.3968, 0.63, 1.72),
        (-212.2231, 0.0408, None),  # 5
        (5.6836, 0.8489, 1.72),
        (16.7357, d7, None),
        (13.5151, 0.1633, 1.7725),
        (1.4751, 0.7513, None),
        (-4.0496, 0.1429, 1.6968),  # 10
        (3.0691, 0.2044, None),
        (3.0462, 0.4043, 1.84666),
        (21.078, d13, None),
        (INF, 0.2449, None),
        (4.6349, 0.5607, 1.66672),  # 15
        (-4.6349, 0.0851, None),
        (-2.9879, 0.2041, 1.68893),
        (-5.1198, d18, None),
        (4.2375, 0.1633, 1.84666),
        (1.9591, 0.5711, 1.51633),  # 20
        (-10.7492, 0.0306, None),
        (3.8768, 0.4255, 1.48749),
        (-14.1764, d23, None),
        (INF, 1.0204, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583699A/embodiment-4")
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
