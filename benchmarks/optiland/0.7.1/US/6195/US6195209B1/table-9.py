"""Projection lens with small lateral color for a small panel, 12.4 mm, F/5, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.62  # no value depends on it
DISTANCE = 1004.99  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.2449e-05, -4.5052e-07, 5.1305e-10, 6.8379e-12, -3.3826e-14, 4.6808e-17),
    2: (-0.1644, 6.4988e-05, 5.0156e-07, -1.2742e-08, 1.8984e-12, 1.2845e-12, -7.6365e-15),
    15: (0.0, 1.5415e-05, -2.424e-09, 1.5005e-10, -1.2277e-12, 5.0941e-15, -6.9312e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-135.7116, 4.0, 1.49174),  # 1
    (12.4471, 17.12749, None),
    (91.5459, 1.5, 1.72916),
    (14.5117, 4.0, 1.76182),
    (372.2407, 8.68741, None),  # 5
    (INF, 11.2119, None),
    (-61.0315, 7.0, 1.43875),
    (-11.4137, 1.8, 1.7495),
    (-27.4207, 0.5, None),
    (147.8397, 5.5, 1.43875),  # 10
    (-25.0976, 0.5, None),
    (-213.9106, 5.0, 1.43875),
    (-29.2561, 0.25, None),
    (-162.7705, 4.0, 1.49174),
    (-37.7819, 1.72992, None),  # 15
    (INF, 25.4, 1.71736),
    (INF, 25.4, 1.5168),
    (INF, 1.35, 1.5168),
    (INF, -0.00262, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-9")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
