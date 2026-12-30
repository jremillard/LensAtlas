"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 16. Optiland 0.7.1.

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
    15: (199.700459, -9.63286e-08, 4.70225e-11, 6.68325e-15, 7.36259e-18),
    16: (-1000.0, 3.33081e-07, 3.43574e-11, 2.93414e-14, 4.49826e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (257.41023, 12.84, 1.6968),  # 1
    (1130.80334, 0.1, None),
    (179.27669, 2.8, 1.61293),
    (61.14283, 20.93, None),
    (318.65098, 2.8, 1.63854),  # 5
    (70.92954, 95.0, None),
    (615.0236, 8.0, 1.80518),
    (-133.53002, 14.15, None),
    (INF, 61.07, None),
    (-60.41649, 2.8, 1.80518),  # 10
    (149.20663, 22.88, 1.713),
    (-58.65602, 0.1, None),
    (128.37404, 19.03, 1.6779),
    (-152.80432, 0.1, None),
    (-722.06424, 3.0, 1.49154),  # 15
    (-6019.57696, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.48932, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-16")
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
