"""Zoom projection lens, 16 elements, 21.32 to 28.35 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19, d25, d33, d35
    1: (40.8, 8.15, 2.43, 10.88, 5.481624),
    2: (4.5, 6.62, 3.95, 16.03, 6.622621),
}


def rows(d12, d19, d25, d33, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (92.3, 3.2, 1.78472),  # 1
        (61.092, 7.6, None),
        (100.539, 13.0, 1.58913),
        (-639.005, 0.5, None),
        (82.393, 2.7, 1.497),  # 5
        (35.903, 10.4, None),
        (127.653, 2.3, 1.497),
        (42.052, 24.0, None),
        (-89.136, 2.3, 1.497),
        (79.123, 0.7, None),  # 10
        (57.85, 10.0, 1.71736),
        (199.948, d12, None),
        (144.43, 2.2, 1.883),
        (46.361, 19.0, None),
        (109.95, 5.2, 1.71736),  # 15
        (-89.666, 15.1, None),
        (INF, 10.0, None),
        (-67.922, 7.5, 1.56883),
        (-143.285, d19, None),
        (114.85, 2.1, 1.835),  # 20
        (48.013, 4.2, None),
        (61.255, 11.0, 1.497),
        (-196.811, 0.4, None),
        (110.43, 8.3, 1.4565),
        (-91.881, d25, None),  # 25
        (369.544, 2.1, 1.834),
        (53.799, 3.5, None),
        (452.303, 5.9, 1.497),
        (-69.395, 3.6, None),
        (-39.47, 1.8, 1.834),  # 30
        (-47.13, 0.5, None),
        (92.644, 11.5, 1.4565),
        (-51.636, d33, None),
        (INF, 93.5, 1.5168),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-5")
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
print(json.dumps(out))
