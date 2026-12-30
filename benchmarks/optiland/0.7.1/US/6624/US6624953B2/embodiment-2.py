"""Document scanner lens, 3 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 618.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -1.056219e-06, 6.325647e-10),
    4: (0.0, 4.885824e-06, 2.916964e-09),
    6: (0.0, -1.602764e-05, -3.346712e-08),
    7: (0.0, -7.834033e-06, -3.339883e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (30.03, 11.43, 1.7757),  # 1
    (173.4, 0.08, None),
    (150.14, 6.01, 1.5882),
    (21.11, 8.76, None),
    (INF, 1.86, None),  # 5
    (-52.7, 11.91, 1.4923),
    (-29.72, 88.66784, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6624953B2/embodiment-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
