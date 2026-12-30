"""Zoom projector lens 28.7 to 34.48 mm F/2, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15
    1: (31.85, 2.68, 1.86),
    2: (21.17, 7.16, 1.43),
    3: (12.03, 11.64, 0.99),
}


def rows(d6, d12, d15):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (109.403, 4.0, 1.81028),  # 1
        (1957.567, 0.1, None),
        (66.686, 2.3, 1.51805),
        (38.539, 4.26, None),
        (175.433, 2.0, 1.51805),  # 5
        (48.864, d6, None),
        (-60.467, 1.3, 1.70384),
        (72.597, 0.11, None),
        (78.956, 3.0, 1.83897),
        (-70.463, 0.2, None),  # 10
        (76.348, 2.5, 1.78968),
        (-795.795, d12, None),
        (-30.825, 1.3, 1.60524),
        (17.965, 3.5, 1.81185),
        (70.954, d15, None),  # 15
        (43.652, 1.5, 1.70384),
        (37.953, 2.06, None),
        (124.147, 3.0, 1.69948),
        (-37.166, 0.2, None),
        (378.251, 1.2, 1.65174),  # 20
        (23.611, 2.6, 1.80768),
        (42.828, 6.22, None),
        (-16.031, 1.4, 1.70384),
        (65.11, 7.0, 1.48898),
        (-20.625, 0.15, None),  # 25
        (269.055, 4.5, 1.72305),
        (-38.925, 0.5, None),
        (40.502, 4.5, 1.60524),
        (INF, 2.0, None),
        (INF, 26.0, 1.51805),  # 30
        (INF, 23.3, 1.81185),
        (INF, 6.99766, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-7")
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
