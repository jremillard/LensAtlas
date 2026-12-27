"""US12468121B2/embodiment-7: wide-angle lens, 6 elements, 2.79 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.79 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (1.9748, 0.38, (1.545, 56.1)),
    (6.5597, -0.013, None),
    (INF, 0.28, None),
    (-5.4843, 0.18, (1.566, 37.4)),  # 5
    (14.1889, -0.031, None),
    (INF, 0.112, None),
    (4.0729, 0.742, (1.544, 56)),
    (-1.9789, 0.328, None),
    (-0.6098, 0.255, (1.686, 18.4)),  # 10
    (-1.0843, 0.03, None),
    (1.8099, 0.43, (1.544, 56)),
    (10.333, 0.045, None),
    (0.7248, 0.28, (1.544, 56)),
    (0.6637, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-3.0902, 3.09407695e-02, -7.93692842e-02, 1.22643423e-01, -2.71535987e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (21.5304, -9.66489114e-02, -1.26511829e-01, -1.09280616e-03, -2.11861993e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-17.793, -3.51204003e-01, 2.90963507e-01, -7.70285363e-01, 1.29454494e+00, -8.63951027e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-90.0, -4.5182992e-01, 5.47229826e-01, -7.01859836e-01, 9.9704581e-01, -5.51709604e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -8.46408687e-02, -5.71753367e-02, 1.66154801e-01, -1.70764407e-01, 1.81248816e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.876869, -4.68461699e-02, -1.55655495e-01, 6.27239015e-01, -1.24575035e+00, 1.1779448e+00, -5.19364207e-01, 7.88766647e-02, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 3.92064471e-01, -4.84226748e-01, 6.2721363e-01, -1.12206223e-02, -1.96852085e+00, 3.71883619e+00, -2.97876416e+00, 1.00175218e+00, -3.06738856e-02, -3.8896518e-02, 0.0),
    11: (-0.860349, -1.25608548e-01, 4.23889167e-01, -5.29760705e-01, 3.54401761e-01, -8.40337213e-02, -8.86444183e-03, 4.55630141e-03, 0.0, 0.0, 0.0, 0.0),
    12: (-7.01877, 6.82069492e-02, -7.54575609e-03, -7.79716359e-02, 6.86857343e-02, -3.63663399e-02, 1.1542797e-02, -1.8796466e-03, 1.19573635e-04, 0.0, 0.0, 0.0),
    13: (7.34216, 2.84981566e-01, -3.04324244e-01, 2.0834393e-01, -1.26086683e-01, 5.91349567e-02, -1.81056761e-02, 3.27605227e-03, -3.15543084e-04, 1.24396089e-05, 0.0, 0.0),
    14: (-3.0357, 1.88592835e-03, -3.00328163e-01, 2.56998576e-01, -1.03612067e-01, 2.51701104e-02, -3.61180879e-03, -1.52764494e-05, 1.45903366e-04, -3.16921481e-05, 2.96577349e-06, -1.06404012e-07),
    15: (-1.97689, -1.46986577e-01, -9.4133383e-02, 1.79762457e-01, -1.29081668e-01, 5.71434884e-02, -1.70203049e-02, 3.45670592e-03, -4.698495e-04, 4.06653181e-05, -2.01384156e-06, 4.3155894e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
