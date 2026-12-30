"""Zoom lens, 19 elements, 36 to 295 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d25, d33
    1: (1.35, 33.6, 6.92, 34.45, 74.64601),
    2: (36.55, 21.79, 43.88, 11.05, 74.20271),
    3: (60.01, 8.61, 68.52, 0.03, 74.15276),
}


def rows(d5, d14, d22, d25, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (149.55, 3.6, 1.72047),  # 1
        (73.29, 12.0, 1.497),
        (-246.64, 0.1, None),
        (59.42, 7.4, 1.497),
        (141.23, d5, None),  # 5
        (121.18, 1.7, 1.883),
        (23.5, 6.8, None),
        (-58.57, 2.4, 1.84666),
        (-33.14, 1.5, 1.883),
        (130.98, 1.05, None),  # 10
        (53.52, 4.0, 1.84666),
        (-56.65, 1.2, None),
        (-36.88, 1.5, 1.883),
        (1952.54, d14, None),
        (INF, 0.0, None),  # 15
        (212.18, 3.6, 1.51633),
        (-89.3, 0.1, None),
        (280.09, 3.6, 1.51633),
        (-63.2, 0.1, None),
        (99.35, 5.6, 1.55963),  # 20
        (-46.35, 1.6, 1.80518),
        (-198.45, d22, None),
        (-93.3, 4.5, 1.80518),
        (-25.74, 1.5, 1.883),
        (344.44, d25, None),  # 25
        (1402.95, 2.0, 1.72825),
        (101.24, 11.5, 1.618),
        (-51.31, 0.1, None),
        (104.12, 7.0, 1.51633),
        (-167.55, 10.0, None),  # 30
        (-54.92, 2.5, 1.80518),
        (-113.69, 5.5, 1.49388),
        (-87.57, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4896950A/example-11")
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
