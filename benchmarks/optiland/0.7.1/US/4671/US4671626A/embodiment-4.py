"""Camera lens, 5 elements, 100 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -5.3758636e-07, 5.7219712e-11, -5.3440595e-13, 2.5120249e-16, 1.0606701e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (43.94, 10.6, 1.713),  # 1
    (149.478, 0.31, None),
    (50.409, 7.2, 1.5916),
    (28.529, 27.46, None),
    (-30.454, 3.5, 1.75),  # 5
    (-580.252, 2.6, None),
    (-98.629, 5.7, 1.834),
    (-44.344, 0.31, None),
    (456.704, 7.8, 1.7885),
    (-58.342, 71.5412, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4671626A/embodiment-4")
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
