"""US11644651B2/embodiment-2: miniature camera lens, 8 elements, 8.5 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 8.5 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.54, None),  # 1
    (6.011, 1.5, (1.66, 20.4)),
    (51.572, 0.571, None),
    (-128.493, 0.446, (1.566, 37.4)),
    (2.325, 4.017, None),  # 5
    (3.487, 1.05, (1.544, 56)),
    (-5.273, -0.13, None),
    (INF, 0.295, None),  # 8: stop
    (-3.775, 0.415, (1.639, 23.5)),
    (100.0, 0.2, None),  # 10
    (24.321, 0.9, (1.569, 56.1)),
    (-5.294, 2.71, None),
    (-7.323, 0.453, (1.669, 19.5)),
    (-4.971, 0.132, None),
    (10.698, 0.323, (1.544, 56)),  # 15
    (2.812, 2.533, None),
    (-21.67, 0.626, (1.669, 19.5)),
    (-7.253, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.035, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.3628, 4.305e-03, -4.9796e-04, 1.2985e-04, 1.061e-05, -5.6807e-06, 6.5353e-07, 0.0),
    3: (10.0, 2.0326e-02, -8.3886e-03, 3.729e-03, -7.8894e-04, 5.6206e-05, 4.7824e-06, 0.0),
    4: (-90.0, -3.8362e-02, -2.2768e-03, 1.0468e-02, -5.3907e-03, 1.2324e-03, -1.0924e-04, 0.0),
    5: (-6.9993, -7.1512e-03, -1.1586e-02, 1.3952e-02, -6.8411e-03, 1.6316e-03, -1.548e-04, 0.0),
    6: (-14.952, 4.2193e-02, -2.0262e-02, 9.15e-03, -3.1932e-03, 6.296e-04, -6.1562e-05, 0.0),
    7: (0.0, 1.5259e-02, 9.7553e-04, -2.1317e-03, 2.6338e-04, 2.7273e-05, -9.8413e-06, 0.0),
    9: (0.0, 4.7011e-02, -9.2826e-03, 7.9814e-04, 6.8684e-05, 0.0, 0.0, 0.0),
    10: (0.0, 3.5676e-02, -8.4418e-03, 1.9214e-03, -1.8055e-04, 2.5893e-07, 0.0, 0.0),
    13: (-74.029, 6.0107e-03, 3.6254e-03, 2.0804e-03, -1.5719e-03, 1.5092e-04, 6.5861e-05, -1.2478e-05),
    14: (0.0, 1.0029e-02, 8.2184e-03, 3.1008e-03, -3.8155e-03, 7.7594e-04, 0.0, 0.0),
    15: (0.0, -1.4465e-01, 9.634e-02, -3.8421e-02, 7.2091e-03, -3.3564e-04, 0.0, 0.0),
    16: (-12.717, -6.6613e-02, 5.0861e-02, -2.313e-02, 5.6557e-03, -3.865e-04, -6.71e-05, 8.4265e-06),
    17: (-16.429, 7.9378e-03, 1.0603e-03, -1.1309e-03, 4.0079e-04, -9.9519e-05, 1.4819e-05, -1.0232e-06),
    18: (0.0, 9.0643e-03, 2.1835e-04, -2.732e-04, -2.905e-05, 1.6309e-05, -1.8383e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11644651B2/embodiment-2")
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
