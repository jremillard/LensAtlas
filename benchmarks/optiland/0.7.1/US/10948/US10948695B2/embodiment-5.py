"""US10948695B2/embodiment-5: miniature camera lens, 7 elements, 4.4 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.4 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.34, 0.642, (1.545, 56)),  # 1
    (5.436, 0.094, None),
    (INF, -0.059, None),  # 3: stop
    (2.259, 0.23, (1.66, 20.4)),
    (1.586, 0.113, None),  # 5
    (2.335, 0.558, (1.544, 55.9)),
    (22.633, 0.18, None),
    (INF, 0.326, None),
    (-38.051, 0.224, (1.669, 19.5)),
    (67.943, 0.285, None),  # 10
    (-25.033, 0.489, (1.634, 23.8)),
    (-7.141, 0.05, None),
    (3.281, 0.47, (1.669, 19.5)),
    (2.535, 0.447, None),
    (7.51, 0.773, (1.544, 55.9)),  # 15
    (2.294, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1433, -3.1919e-03, -9.4287e-03, 9.6457e-04, -1.0837e-03, 1.2546e-04, 0.0, 0.0, 0.0, 0.0),
    2: (-71.81, 4.9861e-02, -8.0969e-02, 5.0211e-02, -1.609e-02, 1.9837e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.77643, -8.7658e-02, 4.7941e-02, -4.9288e-02, 4.1487e-02, -1.6662e-02, 2.5021e-03, 0.0, 0.0, 0.0),
    5: (-0.70736, -1.3512e-01, 1.0976e-01, -8.8313e-02, 4.5214e-02, -1.077e-02, 9.973e-04, 0.0, 0.0, 0.0),
    6: (-12.721, 7.9993e-02, -7.7148e-02, 9.3246e-02, -8.1582e-02, 3.9663e-02, -7.4806e-03, 0.0, 0.0, 0.0),
    7: (10.0, -1.4458e-02, 2.9694e-03, -1.914e-03, -1.7458e-04, -1.8758e-04, 1.0607e-04, 0.0, 0.0, 0.0),
    9: (-90.0, -1.2665e-01, 6.8633e-02, -1.024e-01, 1.1243e-01, -6.1232e-02, 1.5513e-02, -1.111e-03, 0.0, 0.0),
    10: (-90.0, -1.3251e-01, 4.7961e-02, -6.1524e-02, 4.9074e-02, -3.6184e-03, -1.3267e-02, 5.9682e-03, -7.0146e-04, 0.0),
    11: (10.0, 6.0613e-04, -7.5299e-02, 2.0993e-01, -4.2937e-01, 4.3277e-01, -2.1312e-01, 2.5464e-02, 1.8143e-02, -5.9355e-03),
    12: (0.7189, -5.1008e-01, 1.6079e+00, -2.8541e+00, 3.1843e+00, -2.3503e+00, 1.1353e+00, -3.4138e-01, 5.6875e-02, -3.8892e-03),
    13: (-90.0, -4.8481e-01, 1.2911e+00, -2.1829e+00, 2.3207e+00, -1.6443e+00, 7.7599e-01, -2.3414e-01, 4.0744e-02, -3.0997e-03),
    14: (-30.853, -9.6694e-02, 1.4274e-01, -1.6329e-01, 1.099e-01, -4.6964e-02, 1.3048e-02, -2.2827e-03, 2.2745e-04, -9.7973e-06),
    15: (-62.28, -1.7155e-01, 1.1774e-01, -5.0826e-02, 5.9229e-03, 4.3401e-03, -2.0747e-03, 3.918e-04, -3.5281e-05, 1.2469e-06),
    16: (-9.8744, -6.5163e-02, 3.1288e-02, -1.1265e-02, 2.4593e-03, -3.3309e-04, 2.7299e-05, -1.2024e-06, 1.4234e-08, 6.2469e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-5")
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
