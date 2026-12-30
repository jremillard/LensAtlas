"""Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 9. Optiland 0.7.1.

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
    15: (101.211102, 2.53221e-08, 6.66013e-11, 9.25652e-15, 7.2083e-18),
    16: (-2000.0, 3.89066e-07, 4.57664e-11, 3.61257e-14, 4.44744e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (209.28882, 18.0, 1.6968),  # 1
    (740.90423, 0.2, None),
    (190.31778, 5.0, 1.61293),
    (59.32194, 21.02, None),
    (338.4294, 4.0, 1.63854),  # 5
    (69.6394, 95.0, None),
    (320.8946, 14.0, 1.69894),
    (-110.81612, 3.3, None),
    (INF, 55.46, None),
    (-60.17964, 10.83, 1.84666),  # 10
    (162.6294, 26.0, 1.6968),
    (-59.95669, 0.2, None),
    (126.5612, 23.0, 1.62299),
    (-141.09431, 0.2, None),
    (-515.53888, 3.0, 1.49154),  # 15
    (-1317.55068, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.38207, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-9")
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
