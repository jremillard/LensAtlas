"""Zoom projector lens 15.11 to 17.97 mm F/1.95, embodiment 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 15
EPD = 0.76  # no value depends on it

POSITIONS = {  # d6, d12, d21, d24
    1: (18.15, 2.8, 2.37, 0.5),
    2: (11.65, 4.61, 3.01, 4.56),
    3: (5.14, 7.12, 2.94, 8.62),
}


def rows(d6, d12, d21, d24):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (147.162, 4.0, 1.81185),  # 1
        (628.24, 0.1, None),
        (75.405, 2.5, 1.48898),
        (30.076, 7.07, None),
        (127.881, 2.5, 1.48898),  # 5
        (37.514, d6, None),
        (91.075, 2.0, 1.77582),
        (42.131, 30.9, None),
        (726.724, 2.5, 1.81028),
        (-837.17, 11.14, None),  # 10
        (51.105, 2.5, 1.70384),
        (-166.299, d12, None),
        (82.296, 1.5, 1.78968),
        (17.67, 4.28, None),
        (54.339, 2.5, 1.81028),  # 15
        (1381.022, 20.06, None),
        (-1313.376, 4.54, 1.78968),
        (-29.086, 0.15, None),
        (-67.76, 1.5, 1.81028),
        (26.243, 4.6, 1.72305),  # 20
        (141.343, d21, None),
        (-232.677, 1.4, 1.70384),
        (36.413, 6.5, 1.48898),
        (-35.531, d24, None),
        (54.29, 4.0, 1.72305),  # 25
        (-208.648, 2.0, None),
        (INF, 40.0, 1.74753),
        (INF, 25.0, 1.74753),
        (INF, 6.980843, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-12")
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
