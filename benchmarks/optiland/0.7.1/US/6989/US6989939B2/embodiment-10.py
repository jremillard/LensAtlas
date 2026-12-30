"""Zoom projector lens 15.09 to 17.97 mm F/1.97, embodiment 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 15
EPD = 0.75  # no value depends on it

POSITIONS = {  # d6, d12, d21, d26
    1: (19.23, 2.79, 1.93, 0.5),
    2: (12.44, 4.6, 3.06, 4.35),
    3: (5.64, 7.64, 2.96, 8.21),
}


def rows(d6, d12, d21, d26):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (118.138, 4.0, 1.81185),  # 1
        (379.689, 0.1, None),
        (63.562, 2.5, 1.48898),
        (29.666, 7.82, None),
        (120.033, 2.5, 1.48898),  # 5
        (34.869, d6, None),
        (89.046, 2.0, 1.77582),
        (43.255, 32.17, None),
        (559.238, 1.5, 1.81028),
        (1216.286, 3.23, None),  # 10
        (41.462, 2.5, 1.70384),
        (-271.281, d12, None),
        (173.792, 1.5, 1.78968),
        (17.073, 4.28, None),
        (58.915, 2.5, 1.81028),  # 15
        (-423.087, 18.58, None),
        (-126.426, 4.47, 1.78968),
        (-25.063, 0.15, None),
        (-67.485, 4.5, 1.72305),
        (-20.662, 1.5, 1.81028),  # 20
        (179.796, d21, None),
        (-1206.535, 1.4, 1.70384),
        (35.493, 6.5, 1.48898),
        (-47.582, 0.15, None),
        (1122.511, 2.5, 1.72305),  # 25
        (-270.824, d26, None),
        (60.033, 4.0, 1.69948),
        (-124.095, 2.0, None),
        (INF, 40.0, 1.74753),
        (INF, 25.0, 1.74753),  # 30
        (INF, 6.984374, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-10")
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
