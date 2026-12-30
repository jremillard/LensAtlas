"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.43 to 2.19. Optiland 0.7.1.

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

POSITIONS = {  # d3, d8, d19
    1: (40.195, 0.837, 0.2813989),
    2: (19.792, 7.069, 0.2813118),
    3: (2.2, 22.5, 0.2810773),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-192.77, 1.3, 1.6935),  # 1
        (16.973, 3.2, 1.80518),
        (29.745, d3, None),
        (108.645, 1.0, 1.80518),
        (20.936, 2.9, 1.6935),  # 5
        (-127.41, 0.1, None),
        (30.443, 2.5, 1.6935),
        (-78.08, d8, None),
        (INF, 5.0, 1.5168),
        (INF, 1.2, None),  # 10
        (INF, 1.4, None),
        (7.367, 2.5, 1.805),
        (11.37, 1.0, None),
        (73.341, 1.8, 1.7569),
        (5.816, 2.2, None),  # 15
        (14.02, 2.6, 1.6935),
        (-16.388, 2.0, None),
        (INF, 8.5, 1.45851),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-9")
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
