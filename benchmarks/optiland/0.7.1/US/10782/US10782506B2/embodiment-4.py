"""US10782506B2/embodiment-4: miniature camera lens, 6 elements, 1.15 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.15 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.243, 0.5, (1.61, 57.9)),  # 1
    (1.224, 0.957, None),
    (-1.746, 0.973, (1.853, 39)),
    (-2.475, 0.174, None),
    (1.323, 0.403, (1.518, 63.5)),  # 5
    (-2.746, -0.035, None),
    (INF, 0.498, None),  # 7: stop
    (-16.531, 0.595, (1.544, 56)),
    (-0.811, 0.104, None),
    (-0.361, 0.22, (1.669, 19.5)),  # 10
    (-0.824, 0.08, None),
    (0.626, 0.318, (1.56, 40)),
    (0.962, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.403, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-17.903, 2.207e-04, 1.1122e-03, -1.3032e-04, -5.3186e-06, 0.0),
    2: (-0.80072, -6.7759e-02, 7.7609e-02, -5.7811e-02, 2.7983e-02, 0.0),
    3: (-2.3869, -5.284e-02, 1.0984e-01, -4.8038e-02, 4.5727e-03, 0.0),
    4: (3.789, 9.6339e-02, 1.5349e-01, -1.1533e-01, 1.8457e-01, 0.0),
    5: (1.6941, -1.4435e-01, 1.1122e-02, -3.1924e-01, 0.0, 0.0),
    6: (-19.349, -2.6698e-01, 2.1004e-01, -3.3392e-02, 0.0, 0.0),
    8: (81.974, -3.7429e-01, 8.7898e-01, -5.2246e+00, 6.8071e+00, 0.0),
    9: (-1.2948, -1.0711e-01, -8.7749e-01, 2.0823e-01, 2.7177e+00, -1.5365e+00),
    10: (-2.9193, -5.0771e-01, 1.1272e+00, -3.1957e+00, 8.6898e+00, -7.5925e+00),
    11: (-2.5527, 4.0303e-01, -9.076e-01, 2.2854e+00, -2.2005e+00, 6.6038e-01),
    12: (-5.3659, -1.7086e-01, -5.2219e-01, 7.6208e-01, -3.7239e-01, 6.511e-02),
    13: (-0.98612, -6.3835e-01, 2.9678e-01, -8.9063e-02, -3.9488e-03, 1.0841e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782506B2/embodiment-4")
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
