"""Zoom lens, 10 elements, 9.344 to 25.941 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.687, 16.606, 0.2491378),
    2: (9.256, 1.372, 7.266, 0.2489011),
    3: (16.561, 0.5, 0.832, 0.2493006),
}


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (24.1655, 1.75, 1.84666),  # 1
        (19.4072, 0.7, None),
        (21.3479, 6.3, 1.6968),
        (197.0232, d4, None),
        (38.6579, 0.9, 1.6968),  # 5
        (8.8816, 4.2, None),
        (-24.499, 1.0, 1.6968),
        (35.9947, d8, None),
        (20.9191, 2.6, 1.84666),
        (928.2106, d10, None),  # 10
        (INF, 2.5, None),
        (18.1436, 6.0, 1.7725),
        (-43.3346, 0.85, None),
        (-17.9866, 3.0, 1.84666),
        (25.0721, 2.5792, None),  # 15
        (-2771.2828, 2.7, 1.6968),
        (-24.7556, 0.15, None),
        (73.8479, 3.6, 1.6968),
        (-26.1689, 0.0, None),
        (18.5533, 2.8, 1.6968),  # 20
        (59.0346, 8.9704, None),
        (INF, 5.1, 1.54771),
        (INF, 1.5, None),
        (INF, 1.3, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-9")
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
