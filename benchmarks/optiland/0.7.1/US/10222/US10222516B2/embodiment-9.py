"""US10222516B2/embodiment-9: miniature camera lens, 5 elements, 3.46 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.46 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.278, None),  # 1: stop
    (1.141, 0.487, (1.544, 55.9)),
    (8.509, 0.048, None),
    (-10.898, 0.22, (1.639, 23.5)),
    (4.965, 0.323, None),  # 5
    (-18.414, 0.241, (1.639, 23.5)),
    (-24.639, 0.52, None),
    (-93.665, 0.473, (1.544, 55.9)),
    (-1.365, 0.28, None),
    (-2.725, 0.307, (1.544, 55.9)),  # 10
    (1.514, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.274721, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.4401, 2.7519e-01, -4.6596e-02, -1.6721e-01, -7.5102e-02, 1.2757e+00, -1.8902e+00, 0.0),
    3: (0.14225, -1.4417e-01, -5.6288e-01, 4.0542e+00, -9.621e+00, 9.1258e+00, -3.1352e+00, 0.0),
    4: (-82.89, -1.0143e-01, 1.5292e-01, 2.0008e+00, -5.3044e+00, 4.0508e+00, 0.0, 0.0),
    5: (26.351, 4.5345e-02, 5.6853e-01, -3.6852e-01, -2.7012e-01, 1.3056e+00, 0.0, 0.0),
    6: (-99.0, -2.9326e-01, -3.5114e-01, 2.1298e+00, -5.6164e+00, 8.3818e+00, -4.8602e+00, 0.0),
    7: (-89.496, -2.7674e-01, 3.5663e-02, 2.2566e-01, -6.4965e-01, 1.2484e+00, -6.8854e-01, 0.0),
    8: (-99.0, 7.1448e-02, -9.1146e-02, 1.7478e-02, -8.6317e-02, 6.9063e-02, -1.4041e-02, 0.0),
    9: (-10.52, -1.9396e-02, 3.8136e-01, -5.7576e-01, 3.8303e-01, -1.3509e-01, 2.4499e-02, -1.7942e-03),
    10: (0.024732, -3.5725e-02, 2.0099e-02, 2.6136e-02, -2.0246e-02, 5.809e-03, -7.7133e-04, 3.9767e-05),
    11: (-13.0, -1.1909e-01, 6.5475e-02, -3.0014e-02, 8.8658e-03, -1.5685e-03, 1.4933e-04, -5.7209e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222516B2/embodiment-9")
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
