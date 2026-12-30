"""Zoom projector lens 15.11 to 17.98 mm F/1.98, embodiment 9. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d14, d21, d26
    1: (19.7, 2.79, 4.28, 2.1, 0.5),
    2: (12.3, 5.11, 4.28, 2.96, 4.72),
    3: (4.89, 7.38, 4.33, 3.83, 8.93),
}


def rows(d6, d12, d14, d21, d26):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (116.411, 4.0, 1.81185),  # 1
        (366.288, 0.1, None),
        (64.428, 2.5, 1.48898),
        (29.571, 8.43, None),
        (130.438, 2.5, 1.48898),  # 5
        (36.973, d6, None),
        (76.885, 2.0, 1.77582),
        (36.028, 31.21, None),
        (344.55, 1.5, 1.81028),
        (177.414, 2.45, None),  # 10
        (46.425, 2.5, 1.70384),
        (-119.52, d12, None),
        (260.329, 1.5, 1.78968),
        (18.197, d14, None),
        (48.254, 2.5, 1.81028),  # 15
        (-362.887, 17.68, None),
        (-217.908, 5.27, 1.78968),
        (-26.494, 0.15, None),
        (-62.969, 4.5, 1.72305),
        (-20.305, 1.5, 1.81028),  # 20
        (144.925, d21, None),
        (-459.74, 1.4, 1.70384),
        (35.027, 7.0, 1.48898),
        (-45.952, 0.15, None),
        (569.94, 2.5, 1.72305),  # 25
        (-253.241, d26, None),
        (69.101, 4.0, 1.69948),
        (-106.247, 2.0, None),
        (INF, 40.0, 1.74753),
        (INF, 25.0, 1.74753),  # 30
        (INF, 6.972168, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989939B2/embodiment-9")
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
