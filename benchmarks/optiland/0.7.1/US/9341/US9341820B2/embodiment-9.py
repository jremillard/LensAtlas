"""US9341820B2/embodiment-9: miniature camera lens, 5 elements, 7.81 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.81 / 1.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.369, None),  # 1: stop
    (4.256, 0.98, (1.544, 55.9)),
    (10.566, 1.015, None),
    (-27.721, 0.5, (1.633, 23.4)),
    (6.825, 0.386, None),  # 5
    (2.59, 1.123, (1.544, 55.9)),
    (2.787, 0.482, None),
    (2.664, 1.68, (1.544, 55.9)),
    (4.971, 0.485, None),
    (2.184, 0.909, (1.53, 55.8)),  # 10
    (1.957, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.958, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7257, -9.0723e-04, -7.1174e-04, 5.7658e-05, -4.653e-05, 7.5583e-06, -9.0739e-07, 0.0),
    3: (-14.703, -8.7041e-03, -1.705e-03, 3.6757e-04, -8.4903e-05, 1.186e-05, -8.5881e-07, 0.0),
    4: (-50.0, -1.7874e-02, -2.5207e-03, 1.6376e-03, -3.6875e-04, 6.956e-05, -8.0356e-06, 3.6294e-07),
    5: (2.9909, -2.5164e-02, 1.9995e-03, -4.5654e-05, 1.0978e-05, 5.1926e-06, -9.3665e-07, 7.3674e-09),
    6: (-0.2779, -2.377e-02, 3.9031e-03, -1.2303e-03, 1.5859e-04, -1.7682e-06, -7.4364e-07, 1.2945e-08),
    7: (0.0, -3.2411e-02, 5.0197e-03, -2.6624e-03, 6.6021e-04, -9.4952e-05, 8.9509e-06, -4.4528e-07),
    8: (-1.898, -1.9548e-03, 4.0671e-03, -2.4874e-03, 7.9789e-04, -1.824e-04, 2.4274e-05, -1.372e-06),
    9: (-20.0, -1.4866e-02, 2.1752e-02, -7.7154e-03, 1.6639e-03, -2.0773e-04, 9.5262e-06, 8.4835e-08),
    10: (-6.7345, -2.1419e-02, -1.4158e-02, 1.2313e-02, -4.9403e-03, 1.1618e-03, -1.4813e-04, 7.7003e-06),
    11: (-3.555, -2.578e-02, -1.4664e-03, 3.5233e-03, -1.3981e-03, 2.8974e-04, -3.1958e-05, 1.4702e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
