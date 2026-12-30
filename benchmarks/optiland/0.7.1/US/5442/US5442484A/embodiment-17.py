"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 17. Optiland 0.7.1.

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
    15: (200.952916, -1.06096e-07, 5.89142e-11, 7.36031e-15, 7.01461e-18),
    16: (404.800069, 3.74221e-07, 1.90386e-11, 3.10185e-14, 6.70009e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (241.86167, 17.0, 1.6968),  # 1
    (1042.70429, 0.2, None),
    (197.11785, 5.0, 1.61293),
    (60.44744, 21.03, None),
    (352.58126, 4.0, 1.63854),  # 5
    (69.85648, 93.0, None),
    (637.3551, 14.0, 1.80518),
    (-125.28619, 11.45, None),
    (INF, 59.18, None),
    (-60.25897, 3.0, 1.80518),  # 10
    (132.82538, 25.5, 1.713),
    (-58.94358, 0.2, None),
    (120.98851, 22.0, 1.6502),
    (-145.87655, 0.2, None),
    (-713.93564, 3.0, 1.5254),  # 15
    (1131.46191, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.49533, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-17")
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
