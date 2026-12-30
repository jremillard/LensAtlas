"""Endoscope objective F/2.268, field 153.1 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.0224, -0.0021875, 0.0036823, -4.8693e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.1304, 0.6359, 1.883),  # 1
    (1.1526, 0.8744, None),
    (-7.8935, 0.7631, 1.8335),
    (-2.9285, 0.3816, None),
    (INF, 0.0477, None),  # 5
    (INF, 1.3355, 1.72916),
    (-1.5517, 0.4769, 1.8335),
    (-4.186, 0.159, None),
    (INF, 1.5103, 1.56384),
    (-1.8219, 0.318, None),  # 10
    (4.2353, 2.2258, 1.72916),
    (-2.5835, 1.0334, 1.8335),
    (INF, 0.05734144, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5119238A/embodiment-7")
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
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
