"""US8390940B2/embodiment-5: miniature camera lens, 6 elements, 2.75 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.75 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.15506, 0.38, (1.544, 55.9)),  # 1
    (57.4695, 0.03, None),
    (INF, 0.063, None),  # 3: stop
    (-21.8107, 0.16, (1.65, 21.4)),
    (2.69065, 0.115, None),  # 5
    (5.863, 0.2, (1.583, 30.2)),
    (4.8978, 0.125, None),
    (2.11428, 0.242, (1.544, 55.9)),
    (2.24986, 0.258, None),
    (-4.2312, 0.397, (1.544, 55.9)),  # 10
    (-0.89838, 0.406, None),
    (-17.1682, 0.22, (1.544, 55.9)),
    (1.03539, 0.3, None),
    (INF, 0.242, (1.517, 64.2)),
    (INF, 0.213, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.336585, 5.53275e-02, 3.91262e-02, 1.16589e-01, -8.28268e-02, 5.59485e-02, 0.0, 0.0),
    2: (50.0, 8.4071e-02, -4.32736e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -3.98789e-02, 1.14342e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-19.634, -1.14609e-01, -3.04905e-01, 8.045e-01, -1.43092e+00, 1.92054e+00, 0.0, 0.0),
    6: (-19.243, -2.5548e-01, -8.20603e-01, 1.14852e-01, 6.27369e-01, 1.9371e+00, 0.0, 0.0),
    7: (26.7017, -1.3175e-01, -1.57994e-01, 2.90548e-01, -4.65602e-02, 5.0153e-01, 0.0, 0.0),
    8: (-26.73, -1.34437e-01, 1.27112e-02, 2.29231e-01, -3.9614e-02, -2.59617e-01, 0.0, 0.0),
    9: (-30.5808, -8.59517e-02, -1.1471e-01, 1.66138e-02, 6.90377e-02, 5.32411e-03, 0.0, 0.0),
    10: (16.4379, -4.2253e-02, 5.34446e-02, 1.42779e+00, -5.46141e+00, 8.97901e+00, -7.67133e+00, 2.70936e+00),
    11: (-3.17626, -1.72389e-01, 7.38812e-02, 6.4516e-01, -6.3009e-01, -1.56643e-01, 3.67541e-01, -1.07363e-01),
    12: (1.0, -5.70447e-01, 7.24075e-01, -6.3629e-01, 3.84191e-01, -1.4601e-01, 3.14902e-02, -2.93293e-03),
    13: (-7.40248, -3.08712e-01, 3.33439e-01, -3.04526e-01, 1.78415e-01, -6.46376e-02, 1.29462e-02, -1.09379e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-5")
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
