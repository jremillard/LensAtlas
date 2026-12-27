"""US9726858B2/embodiment-7: miniature camera lens, 6 elements, 6.01 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.502, None),  # 1: stop
    (1.399, 0.74, (1.54, 59.7)),
    (-18.691, 0.068, None),
    (7.179, 0.24, (1.639, 23.5)),
    (2.084, 0.377, None),  # 5
    (-89.477, 0.24, (1.544, 55.9)),
    (4.302, 0.748, None),
    (32.121, 0.348, (1.53, 55.8)),
    (-18.792, 0.48, None),
    (-6.251, 0.515, (1.65, 21.4)),  # 10
    (-2.889, 0.182, None),
    (-1.624, 0.303, (1.535, 55.7)),
    (-10.519, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.441, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.12424, 1.7833e-02, -1.6863e-02, 4.7831e-02, -4.6814e-02, 2.3748e-02, 0.0),
    3: (-71.368, 4.2233e-03, 1.1745e-01, -1.9367e-01, 1.9263e-01, -8.2053e-02, 0.0),
    4: (25.745, -1.126e-01, 3.189e-01, -3.4712e-01, 3.0395e-01, -1.7591e-01, 0.0),
    5: (1.2664, -1.1306e-01, 4.7259e-01, -5.2266e-01, 1.014e+00, -6.8379e-01, 0.0),
    6: (90.0, 8.2297e-02, 1.3632e-01, 4.3014e-02, 2.6677e-02, -1.2408e-01, 0.0),
    7: (17.494, 1.0361e-01, 1.6699e-01, -3.1348e-01, 4.6277e-01, -3.3833e-01, 0.0),
    8: (81.769, 1.9817e-02, 5.2101e-03, -1.6214e-04, 1.5099e-03, 0.0, 0.0),
    9: (16.376, 6.9801e-03, 6.7154e-03, 3.1114e-03, -2.2673e-04, 0.0, 0.0),
    10: (19.446, 2.9179e-02, -1.248e-01, 7.9809e-02, -2.9983e-02, 6.0215e-03, 1.3508e-04),
    11: (-32.014, -5.8938e-03, -1.2779e-01, 9.5424e-02, -3.5913e-02, 5.6825e-03, -4.5709e-05),
    12: (-13.373, -3.4697e-01, 3.4664e-01, -1.7008e-01, 4.1232e-02, -3.8016e-03, 9.2328e-06),
    13: (-7.1541, -2.5317e-01, 2.5999e-01, -1.3111e-01, 3.6197e-02, -5.3808e-03, 3.4221e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-7")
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
