"""Zoom lens for a television endoscope, 22.636 to 42.793 mm, f/4.9 to 9.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d16, d18
    1: (5.134, 7.527, 2.171, 14.09885),
    2: (7.703, 1.251, 5.879, 13.72724),
}


def rows(d8, d11, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.484, None),  # 1
        (INF, 0.8, 1.51633),
        (INF, 2.8, None),
        (INF, 1.0, 1.51633),
        (INF, 3.1, None),  # 5
        (13.71, 1.37, 1.72),
        (-13.71, 1.0, 1.78472),
        (INF, d8, None),
        (-6.812, 1.5, 1.84666),
        (-3.705, 0.8, 1.62374),  # 10
        (8.719, d11, None),
        (18.929, 2.76, 1.62041),
        (-13.442, 0.2, None),
        (9.197, 4.71, 1.51633),
        (-9.197, 0.8, 1.85026),  # 15
        (23.081, d16, None),
        (INF, 1.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5444574A/embodiment-1")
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
