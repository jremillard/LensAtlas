"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (198.348669, -1.03625e-07, 4.79375e-11, 5.65819e-15, 6.60449e-18),
    16: (-1000.0, 3.17395e-07, 2.42825e-11, 2.77963e-14, 4.71735e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (263.71173, 13.18, 1.6968),  # 1
    (1494.08116, 0.1, None),
    (197.25859, 2.8, 1.61293),
    (62.39665, 19.93, None),
    (300.34894, 2.8, 1.63854),  # 5
    (69.80455, 95.0, None),
    (538.93483, 10.26, 1.80518),
    (-136.51341, 13.07, None),
    (INF, 61.57, None),
    (-60.56141, 2.8, 1.80518),  # 10
    (144.95228, 22.89, 1.713),
    (-58.72942, 0.1, None),
    (128.05226, 18.96, 1.6779),
    (-152.72486, 0.1, None),
    (-729.88175, 3.0, 1.5254),  # 15
    (-8848.89019, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.4853, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-19")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
