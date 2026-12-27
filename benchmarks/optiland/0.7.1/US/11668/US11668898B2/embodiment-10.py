"""US11668898B2/embodiment-10: wide-angle lens, 5 elements, 2.95 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 2.95 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.152, None),  # 1
    (1.54, 0.329, (1.544, 56)),
    (4.229, 0.049, None),
    (INF, 0.393, None),  # 4: stop
    (-17.944, 0.37, (1.544, 56)),  # 5
    (-6.728, -0.192, None),
    (INF, 0.237, None),
    (98.701, 0.394, (1.686, 18.4)),
    (2.53, 0.16, None),
    (3.162, 0.918, (1.529, 45.4)),  # 10
    (-0.67, 0.12, None),
    (-9.881, 0.337, (1.53, 55.8)),
    (0.654, 0.7, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.264, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.598, 8.1846e-02, 7.1405e-02, -4.4623e-01, 9.0034e-01, -9.2495e-01, 0.0, 0.0, 0.0, 0.0),
    3: (-34.96, 4.4827e-02, -1.1634e-01, -2.9821e-02, -2.5757e-02, -3.4279e-01, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.0586e-01, 4.1051e-01, -4.0869e+00, 1.2018e+01, -1.8424e+01, 9.0924e+00, 0.0, 0.0, 0.0),
    6: (-22.123, -8.1995e-01, 4.1324e+00, -1.3462e+01, 2.0328e+01, -1.5637e+01, 5.0399e+00, 0.0, 0.0, 0.0),
    8: (90.0, -1.0644e+00, 3.9485e+00, -9.4425e+00, 9.1059e+00, -1.4754e+00, -1.4002e+00, 0.0, 0.0, 0.0),
    9: (-1.0, -7.4242e-01, 1.4147e+00, -1.9946e+00, 1.5725e+00, -6.5126e-01, 1.2262e-01, 0.0, 0.0, 0.0),
    10: (-87.008, -5.8699e-02, -4.6023e-01, 1.2502e+00, -1.5863e+00, 1.0539e+00, -3.4933e-01, 4.5784e-02, 0.0, 0.0),
    11: (-4.0528, -1.3546e-01, -6.5591e-02, 1.3555e-01, -3.1827e-02, -4.5697e-03, 8.0151e-04, 2.3706e-04, 0.0, 0.0),
    12: (0.0, -8.7165e-02, -5.9621e-01, 1.2325e+00, -1.2087e+00, 7.0027e-01, -2.4839e-01, 5.2929e-02, -6.2292e-03, 3.1163e-04),
    13: (-4.9463, -1.9159e-01, 1.4298e-01, -7.1729e-02, 2.3892e-02, -5.4095e-03, 8.257e-04, -8.108e-05, 4.564e-06, -1.0915e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-10")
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
