"""Projection lens, 13 elements, 86 to 103.3 mm, f/12.3 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d6, d13, d22, d24
    1: (1.0, 4.69, 4.67, 20.41, -6.1977e-06),
    2: (9.24, 3.22, 6.4, 11.92, 3.6377e-06),
    3: (15.86, 1.96, 7.96, 4.99, 1.1048e-06),
}


def rows(d1, d6, d13, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (17.64, 4.12, 1.5145),
        (-109.5, 1.0, 1.85),
        (65.54, 0.15, None),
        (23.9, 1.96, 1.64),  # 5
        (41.2, d6, None),
        (30.01, 4.22, 1.5174),
        (-33.69, 1.0, 1.85),
        (15.23, 0.26, None),
        (15.36, 5.2, 1.4875),  # 10
        (-96.82, 0.2, None),
        (138.63, 2.9, 1.7847),
        (-60.81, d13, None),
        (-17.44, 5.07, 1.6477),
        (-9.4, 1.0, 1.85),  # 15
        (7063.14, 6.68, None),
        (81.44, 5.05, 1.8052),
        (-55.47, 3.88, None),
        (-21.61, 1.5, 1.85),
        (-67.54, 4.58, None),  # 20
        (-25.65, 7.38, 1.5182),
        (-20.42, d22, None),
        (INF, 3.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138493A/embodiment-1")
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
