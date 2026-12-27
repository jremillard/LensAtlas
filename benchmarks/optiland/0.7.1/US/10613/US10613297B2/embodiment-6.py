"""US10613297B2/embodiment-6: miniature camera lens, 6 elements, 3.93 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.395, None),  # 1: stop
    (2.064, 0.604, (1.535, 56.3)),
    (13.942, 0.15, None),
    (31.744, 0.241, (1.671, 19.5)),
    (6.234, 0.351, None),  # 5
    (12.281, 0.545, (1.671, 19.5)),
    (19.059, 0.161, None),
    (-6.488, 0.85, (1.53, 55.8)),
    (-1.726, 0.054, None),
    (10.61, 0.871, (1.671, 19.5)),  # 10
    (4.777, 0.81, None),
    (9.72, 0.35, (1.671, 19.5)),
    (2.068, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.131, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.044803, -6.8954e-05, 1.1455e-02, -1.5824e-02, 1.4981e-02, -5.4757e-03, 7.3752e-04, 0.0),
    3: (-85.513, -1.6917e-02, 1.7874e-03, 9.9155e-02, -1.8341e-01, 1.3924e-01, -4.1187e-02, 1.4349e-03),
    4: (-85.996, -5.8152e-02, 4.2897e-02, 9.2309e-02, -2.0786e-01, 1.5468e-01, -4.1826e-02, 0.0),
    5: (-89.796, -1.7141e-02, 1.63e-02, 6.1324e-02, -1.3718e-01, 1.0052e-01, -2.7812e-02, 0.0),
    6: (83.966, -1.2441e-01, 1.6157e-01, -4.5506e-01, 6.6483e-01, -5.6758e-01, 2.5118e-01, -4.6274e-02),
    7: (-90.0, -1.004e-01, 1.1789e-01, -1.7733e-01, 1.4015e-01, -6.1452e-02, 1.5328e-02, -1.7008e-03),
    8: (2.5855, -5.9844e-02, 1.176e-01, -1.3776e-01, 7.5999e-02, -1.8126e-02, 1.6032e-03, 0.0),
    9: (-0.76758, 4.1042e-02, -7.5052e-02, 9.6916e-02, -9.4768e-02, 5.4712e-02, -1.7011e-02, 2.2364e-03),
    10: (28.918, 1.5365e-02, -4.6986e-02, 2.641e-02, -1.3206e-02, 3.059e-03, -2.3024e-04, 0.0),
    11: (1.6304, -2.6335e-03, -2.8439e-03, -1.4366e-03, 7.554e-04, -1.4271e-04, 1.2752e-05, -4.5459e-07),
    12: (-5.3252, -1.3418e-01, 3.112e-02, 5.9084e-03, -3.9195e-03, 7.3675e-04, -6.3023e-05, 2.0875e-06),
    13: (-0.56269, -1.4589e-01, 5.1295e-02, -1.5663e-02, 3.2746e-03, -4.2785e-04, 3.1028e-05, -9.5633e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10613297B2/embodiment-6")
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
