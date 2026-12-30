"""Endoscope objective, 8 elements, 1 to 0.99 mm, f/3.739 to 3.736. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d11
    1: (1.96471, 0.2825),
    2: (0.63955, 1.60767),
}


def rows(d9, d11):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.5967, 1.883),  # 1
        (1.7036, 0.7062, None),
        (INF, 0.0448, None),
        (INF, 0.8951, 1.518),
        (INF, 0.2796, None),  # 5
        (-4.0284, 0.4485, 1.883),
        (8.3388, 0.1466, None),
        (3.5894, 1.1194, 1.92286),
        (-15.8261, d9, None),
        (-1.5081, 0.7401, 1.77529),  # 10
        (-2.0343, d11, None),
        (INF, 0.0448, None),
        (7.3029, 0.9108, 1.50217),
        (-1.815, 0.3729, 1.95857),
        (-2.9271, 0.0298, None),  # 15
        (INF, 0.0448, None),
        (9.1509, 0.9811, 1.5289),
        (-1.8128, 0.4475, 1.92286),
        (-2.8699, 0.7099, None),
        (INF, 0.0448, None),  # 20
        (INF, 0.0492, 1.53),
        (INF, 5.3823, 1.72916),
        (INF, 0.0149, 1.51),
        (INF, 0.7459, 1.61062),
        (INF, 0.2984, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459443B2/example-4")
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
