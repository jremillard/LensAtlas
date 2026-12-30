"""Zoom projection lens, 12 elements, 34.08 to 42.6 mm, f/2.02 to 2.16. Optiland 0.7.1.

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

POSITIONS = {  # d5, d8, d11, d14
    1: (33.093, 1.984, 9.472, 8.238),
    2: (26.54, 8.737, 11.604, 5.906),
    3: (20.268, 14.001, 14.53, 3.988),
}


def rows(d5, d8, d11, d14):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (80.712, 2.3, 1.58144),  # 1
        (29.496, 8.0, None),
        (314.14, 2.5, 1.48749),
        (28.326, 7.1, 1.7725),
        (50.709, d5, None),  # 5
        (72.203, 6.9, 1.757),
        (-60.884, 2.1, 1.84666),
        (-150.597, d8, None),
        (75.13, 3.9, 1.7725),
        (-264.501, 5.1, None),  # 10
        (INF, d11, None),
        (-48.935, 2.1, 1.56732),
        (21.718, 4.0, 1.84666),
        (40.248, d14, None),
        (-94.253, 2.3, 1.84666),  # 15
        (30.786, 11.3, 1.58913),
        (-42.271, 0.2, None),
        (107.426, 5.5, 1.62041),
        (-117.494, 0.2, None),
        (49.245, 6.3, 1.65844),  # 20
        (455.328, 5.0, None),
        (INF, 30.0, 1.5168),
        (INF, 6.46, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6137638A/embodiment-3")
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
