"""Laser scanning lens, 5 elements, 100 to 70 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (3.53, 141.158369),
    2: (17.12, 113.430954),
}


def rows(d4, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-30.264, 4.71, 1.6),  # 1
        (-28.316, 2.35, None),
        (-25.909, 2.35, 1.67),
        (-95.697, d4, None),
        (-86.42, 16.47, 1.65),  # 5
        (-41.406, 0.59, None),
        (-200.09, 18.24, 1.6),
        (-68.262, 0.29, None),
        (210.95, 13.53, 1.6),
        (-1909.1, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4917483A/table-6")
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
