"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 18. Optiland 0.7.1.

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
    15: (200.354009, -1.10832e-07, 5.36294e-11, 6.56798e-15, 6.77723e-18),
    16: (321.788587, 3.54296e-07, 2.12024e-11, 2.91269e-14, 5.6662e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (246.28621, 17.0, 1.6968),  # 1
    (1088.41351, 0.2, None),
    (206.70541, 5.0, 1.61293),
    (61.27672, 20.63, None),
    (324.37105, 4.0, 1.63854),  # 5
    (69.56946, 93.0, None),
    (718.53096, 14.0, 1.80518),
    (-124.22263, 12.71, None),
    (INF, 58.98, None),
    (-60.81688, 3.0, 1.80518),  # 10
    (134.68545, 25.5, 1.713),
    (-58.81675, 0.2, None),
    (128.92691, 22.0, 1.6779),
    (-152.22962, 0.2, None),
    (-717.64984, 3.21, 1.5254),  # 15
    (1312.42964, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.4962, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-18")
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
