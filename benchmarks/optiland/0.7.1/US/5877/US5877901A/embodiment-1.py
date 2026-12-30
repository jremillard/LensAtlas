"""Super wide zoom lens, 11 elements, 1.61 to 3.11 mm, f/1.4 to 1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.081  # no value depends on it

POSITIONS = {  # d7, d12, d23
    1: (19.13, 1.64, 0.002386),
    2: (8.94, 5.09, 0.003847),
    3: (4.19, 8.2, 0.003047),
}


def rows(d7, d12, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (72.478, 1.0, 1.7725),  # 1
        (7.668, 5.63, None),
        (-137.71, 1.26, 1.6),
        (18.664, 2.47, None),
        (-20.127, 1.33, 1.79348),  # 5
        (8.0, 6.78, 1.7544),
        (-27.233, d7, None),
        (-53.602, 8.0, 1.7),
        (-7.267, 1.03, 1.85),
        (-18.891, 0.1, None),  # 10
        (33.189, 2.73, 1.7725),
        (-27.409, d12, None),
        (INF, 0.5, 1.51633),
        (INF, 1.7, None),
        (-14.541, 2.9, 1.85),  # 15
        (11.097, 3.3, 1.51032),
        (-22.765, 0.1, None),
        (26.979, 4.59, 1.6968),
        (-15.548, 0.26, None),
        (10.011, 2.5, 1.7725),  # 20
        (17.679, 5.36, None),
        (INF, 3.5, 1.49782),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5877901A/embodiment-1")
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
