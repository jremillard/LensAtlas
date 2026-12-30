"""Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (36.78808, 3.465484e-05, -8.59925e-08, 1.243466e-10, -6.474087e-14, -1.184398e-17, 2.229138e-20),
    2: (-14.46703, 3.777526e-05, -1.302444e-07, 2.354844e-10, -1.60596e-13, -2.031669e-18, 3.358394e-20),
    17: (-94.0057, 1.792592e-06, -1.355208e-07, -1.394953e-10, 2.656068e-12, -1.030218e-14, 1.494789e-17),
    18: (-2.357306, 3.537117e-06, -3.292247e-08, -4.805973e-10, 3.393695e-12, -1.007321e-14, 1.18619e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-674.0964, 4.0, 1.49113),  # 1
    (402.8421, 0.25, None),
    (37.515, 2.1, 1.804),
    (21.736, 10.77, None),
    (2217.9, 3.14, 1.712995),  # 5
    (35.336, 18.25, None),
    (313.31, 17.0, 1.816),
    (1904.3, 15.56, None),
    (33.114, 3.0, 1.80518),
    (201.15, 8.02, None),  # 10
    (INF, 15.18, None),
    (-22.032, 1.5, 1.846658),
    (22.032, 6.6, 1.804),
    (-62.301, 2.16, None),
    (41.22, 8.0, 1.8042),  # 15
    (-45.149, 0.25, None),
    (82.62639, 3.336405, 1.49113),
    (-139.4015, 5.03, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.552027, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-8")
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
