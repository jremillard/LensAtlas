"""US10012819B2/embodiment-6: miniature camera lens, 6 elements, 6.764 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.764 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (8.217009284, 0.457, (1.545, 55.96)),
    (19.59647478, 0.0, None),
    (INF, 0.218, None),
    (-1166.797895, 1.011, (1.545, 55.96)),  # 5
    (-5.181667719, 0.165, None),
    (7.183743913, 0.323, (1.661, 20.36)),
    (4.084842908, 0.692, None),
    (8.749697214, 0.767, (1.545, 55.96)),
    (7.6821756, 0.903, None),  # 10
    (-7.674832839, 1.6, (1.545, 55.96)),
    (-2.11542324, 0.1, None),
    (5.242691394, 1.448, (1.584, 29.88)),
    (1.873334182, 1.22, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-54.97713, 2.141283e-03, -6.533558e-03, 2.42018e-03, -8.364024e-04, 1.715207e-04, -1.419922e-05, 2.627732e-07, 1.181645e-09),
    3: (0.0, -1.71936e-02, -6.559308e-04, 3.312401e-04, 9.723968e-06, -3.974019e-06, 1.077724e-06, 1.860312e-07, 0.0),
    5: (0.0, -1.10691e-02, -7.18558e-04, 1.10351e-03, -4.437646e-04, 1.30253e-04, -2.443323e-05, 1.95851e-06, 0.0),
    6: (0.0, 6.286143e-03, -6.325615e-03, 2.117699e-03, -5.549585e-04, 9.204286e-05, -9.043287e-06, 3.710524e-07, 0.0),
    7: (0.0, -2.293567e-03, -1.614139e-03, -1.640239e-04, 4.803218e-05, 1.29778e-06, -5.067361e-07, 1.39666e-08, 0.0),
    8: (-0.3100539, -1.499217e-02, 4.894057e-03, -2.151825e-03, 5.002837e-04, -6.48999e-05, 4.580419e-06, -1.377483e-07, 0.0),
    9: (0.0, -1.66362e-02, 1.741606e-03, -5.069837e-04, 1.768939e-04, -3.361007e-05, 3.14087e-06, -1.121507e-07, 0.0),
    10: (0.0, -1.230635e-02, 1.217858e-03, -4.064987e-04, 7.867711e-05, -9.457026e-06, 5.239905e-07, -8.138439e-09, 0.0),
    11: (-64.51205, -8.870814e-03, 3.855084e-03, -8.732967e-04, 1.02555e-04, -6.244157e-06, 3.497311e-08, 9.258499e-09, 0.0),
    12: (-1.522066, 7.598073e-03, -1.018501e-03, -8.170501e-05, 4.860517e-05, -6.86086e-06, 4.125107e-07, -8.451741e-09, 0.0),
    13: (-36.30347, 2.004971e-03, -1.804423e-03, 2.79494e-04, -2.865027e-05, 1.872598e-06, -6.795961e-08, 1.020687e-09, 0.0),
    14: (-4.427698, -4.565516e-03, 3.274574e-04, -2.508512e-05, 1.33221e-06, -4.370112e-08, 7.757189e-10, -5.714254e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012819B2/embodiment-6")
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
