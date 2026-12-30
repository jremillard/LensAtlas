"""Zoom lens, 11 elements, 9.75 to 28 mm, f/1.43 to 2.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (45.417, 0.748, 0.1693749),
    2: (22.21, 4.272, 0.1698461),
    3: (2.2, 13.0, 0.1698183),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-133.541, 1.3, 1.691),  # 1
        (19.929, 2.6, 1.80518),
        (30.973, d3, None),
        (69.591, 1.0, 1.80518),
        (20.943, 3.3, 1.691),  # 5
        (-67.18, 0.1, None),
        (24.209, 2.8, 1.691),
        (-165.783, d8, None),
        (INF, 5.0, 1.5168),
        (INF, 1.2, None),  # 10
        (INF, 1.4, None),
        (7.746, 1.9, 1.805),
        (9.001, 1.15, None),
        (-114.481, 1.8, 1.7569),
        (8.137, 2.2, None),  # 15
        (-57.149, 1.6, 1.6935),
        (-16.685, 0.1, None),
        (22.56, 2.4, 1.6935),
        (-26.33, 2.0, None),
        (INF, 8.5, 1.45851),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-8")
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
