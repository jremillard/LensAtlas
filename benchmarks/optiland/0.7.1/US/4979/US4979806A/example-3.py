"""Projection lens, 11 elements, 34.8 to 66.7 mm, f/8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d17, d21, d23
    1: (2.2, 8.9, 20.4, 0.0002853931),
    2: (11.43, 5.14, 14.92, -9.36201e-05),
    3: (20.34, 5.81, 5.35, -2.04905e-05),
}


def rows(d5, d17, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-27.33, 1.8, 1.6734),  # 1
        (-17.05, 1.5, None),
        (-16.53, 1.0, 1.7545),
        (-87.43, 0.1, None),
        (INF, d5, None),  # 5
        (28.49, 7.2, 1.4931),
        (-28.75, 1.9, None),
        (-18.11, 2.0, 1.8052),
        (-27.71, 0.2, None),
        (33.94, 7.2, 1.5891),  # 10
        (-33.95, 0.2, None),
        (24.26, 4.8, 1.5168),
        (-1354.41, 1.35, None),
        (-33.59, 3.1, 1.805),
        (17.69, 3.8, None),  # 15
        (53.48, 3.9, 1.6477),
        (-52.22, d17, None),
        (-24.73, 3.3, 1.7725),
        (34.47, 2.1, None),
        (33.19, 5.1, 1.6195),  # 20
        (-91.15, d21, None),
        (INF, 3.0, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4979806A/example-3")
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
