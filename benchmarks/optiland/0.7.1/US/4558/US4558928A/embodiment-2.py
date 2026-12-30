"""Telephoto lens, 11 elements, 97.547 to 100 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (10.19, 3.04, 17.92, 31.8741),
    2: (12.34, 3.28, 15.53, 31.87754),
    3: (16.74, 4.36, 10.05, 31.88738),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (51.29, 10.99, 1.497),  # 1
        (-257.523, 0.19, None),
        (48.023, 7.05, 1.617),
        (184.055, 2.95, None),
        (-425.917, 2.82, 1.65412),  # 5
        (31.502, 2.85, None),
        (38.755, 6.43, 1.497),
        (396.639, d8, None),
        (-89.189, 3.67, 1.734),
        (-53.471, 2.04, 1.4645),  # 10
        (85.186, d11, None),
        (304.044, 4.12, 1.68893),
        (-51.869, 1.65, 1.52682),
        (29.373, d14, None),
        (69.887, 4.44, 1.788),  # 15
        (-43.89, 1.2, None),
        (-42.811, 1.39, 1.61293),
        (27.804, 4.2, 1.6779),
        (-355.714, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4558928A/embodiment-2")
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
