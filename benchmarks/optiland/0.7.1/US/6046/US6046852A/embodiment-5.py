"""Zoom lens, 13 elements, 82.2 to 233.6 mm, f/4.6 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (3.3, 22.913, 18.566, 29.195237),
    2: (25.679, 7.665, 7.464, 51.215762),
    3: (34.769, 1.036, 0.874, 75.751498),
}


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (103.105, 1.7, 1.61293),  # 1
        (47.562, 6.46, 1.4931),
        (-214.862, 0.1, None),
        (50.735, 3.82, 1.4931),
        (247.066, d5, None),  # 5
        (-70.232, 1.83, 1.713),
        (33.675, 1.0, None),
        (20.095, 2.0, 1.51728),
        (24.008, 2.0, None),
        (30.117, 1.215, 1.51728),  # 10
        (19.468, 1.0, None),
        (27.326, 2.75, 1.67339),
        (157.462, d13, None),
        (INF, 1.38, None),
        (86.768, 1.3, 1.84666),  # 15
        (28.577, 2.46, None),
        (46.617, 2.84, 1.5168),
        (-58.745, 0.4, None),
        (34.744, 4.55, 1.5168),
        (-42.47, d20, None),  # 20
        (488.716, 1.08, 1.713),
        (24.791, 1.54, None),
        (-153.247, 3.48, 1.67339),
        (-17.314, 1.13, 1.7545),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6046852A/embodiment-5")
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
