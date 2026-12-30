"""Laser scanning lens, 5 elements, 100 to 70 mm, f/50. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d5, d11
    1: (20.0, 3.53, 133.602022),
    2: (5.18, 37.77, 114.189109),
}


def rows(d1, d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (INF, d1, None),  # 1
        (-40.603, 4.71, 1.6),
        (-55.421, 2.35, None),
        (-46.421, 2.35, 1.6),
        (-80.026, d5, None),  # 5
        (-79.012, 20.0, 1.65),
        (-58.09, 0.59, None),
        (-537.28, 22.0, 1.63),
        (-111.38, 0.29, None),
        (219.88, 13.53, 1.6),  # 10
        (-256.74, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4917483A/table-8")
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
