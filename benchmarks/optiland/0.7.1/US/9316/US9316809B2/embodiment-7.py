"""US9316809B2/embodiment-7: miniature camera lens, 4 elements, 2.73 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.73 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.189, 0.373, (1.544, 55.9)),  # 1
    (14.565, 0.002, None),
    (INF, 0.295, None),  # 3: stop
    (-1.304, 0.301, (1.634, 23.8)),
    (-1.99, 0.476, None),  # 5
    (-1.332, 0.261, (1.544, 55.9)),
    (-3.859, 0.11, None),
    (0.839, 0.869, (1.544, 55.9)),
    (1.136, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1432, 6.8974e-02, 4.8658e-02, -2.0737e-01, -3.7613e-01, -7.6563e-01, -2.4506e+00, -4.4067e+00),
    2: (-90.0, 3.295e-02, -2.1958e+00, 1.4443e+01, -5.2107e+01, 6.3495e+01, -1.0796e-01, 2.193e-02),
    4: (-5.9923, -1.0662e-01, -1.7749e-01, -6.8064e-01, -2.4641e+00, 2.1228e+01, -4.1081e+01, 1.5163e-01),
    5: (-30.026, 1.2026e-01, -4.124e-02, 2.9738e-01, -4.303e-02, -3.4453e-01, -6.663e-02, 8.982e-01),
    6: (-31.479, 3.575e-01, -5.8625e-01, 5.8878e-01, -4.2442e-01, 1.8468e-01, -3.8528e-02, -3.1857e-03),
    7: (-1.0, 7.0281e-03, -1.5258e-02, 3.0846e-02, -1.902e-02, 2.0591e-03, -1.2067e-03, 6.3612e-04),
    8: (-6.4689, -3.9319e-02, -1.2935e-01, 1.3429e-01, -5.9597e-02, 1.4956e-02, -2.1202e-03, 1.3415e-04),
    9: (-3.9816, -4.7913e-02, -1.4618e-02, 1.9491e-02, -8.8148e-03, 2.2571e-03, -3.5511e-04, 2.6712e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-7")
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
