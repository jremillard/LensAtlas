"""Zoom lens for a microfilm projector, 113.8 to 79.8 mm, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15, d17
    1: (2.043, 2.494, 92.766, 0.179943),
    2: (21.483, 15.467, 60.354, 0.190203),
    3: (33.754, 30.718, 32.832, 0.170166),
}


def rows(d4, d11, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (48.179, 2.2, 1.834),  # 1
        (29.867, 4.39, None),
        (29.577, 3.5, 1.7552),
        (39.156, d4, None),
        (29.022, 4.0, 1.6968),  # 5
        (338.915, 2.41, None),
        (-54.049, 6.79, 1.64769),
        (29.959, 2.0, None),
        (INF, 1.5, None),
        (81.06, 4.95, 1.6968),  # 10
        (-39.251, d11, None),
        (-50.249, 4.24, 1.74077),
        (-36.674, 7.41, None),
        (-34.029, 2.87, 1.56732),
        (-137.546, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4938572A/table-2")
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
