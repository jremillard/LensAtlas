"""US10852514B2/embodiment-5: miniature camera lens, 5 elements, 3.6 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.6 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.309, None),  # 1: stop
    (1.36, 0.576, (1.545, 56.1)),
    (5.195, 0.058, None),
    (7.325, 0.21, (1.669, 19.4)),
    (3.208, 0.165, None),  # 5
    (INF, 0.159, None),
    (-17.131, 0.406, (1.544, 56)),
    (-11.488, 0.409, None),
    (-15.5, 0.447, (1.544, 56)),
    (-1.95, 0.919, None),  # 10
    (-1.227, 0.34, (1.534, 55.9)),
    (-32.2, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.191, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.1643, 4.0282e-01, -6.2358e-01, 1.2207e+00, -1.7732e+00, 1.5289e+00, -5.7411e-01, 0.0, 0.0, 0.0),
    3: (0.0, -2.396e-01, 4.6456e-01, -4.0805e-01, -2.3214e-01, 9.3163e-01, -6.9839e-01, 0.0, 0.0, 0.0),
    4: (-25.208, -2.4471e-01, 5.5533e-01, 1.6362e-01, -2.2338e+00, 3.6628e+00, -2.0613e+00, 0.0, 0.0, 0.0),
    5: (3.3421, -2.886e-03, -6.0802e-01, 6.8511e+00, -2.7005e+01, 5.5878e+01, -5.8672e+01, 2.4715e+01, 0.0, 0.0),
    7: (0.0, -1.9702e-01, -4.3053e-02, 6.8988e-01, -2.9957e+00, 5.3374e+00, -4.6073e+00, 1.5995e+00, 0.0, 0.0),
    8: (-88.545, -2.5329e-01, 5.1395e-01, -1.8461e+00, 3.6388e+00, -4.1126e+00, 2.383e+00, -5.2912e-01, 0.0, 0.0),
    9: (0.0, -1.7896e-01, 3.332e-01, -9.7598e-01, 1.7276e+00, -1.9776e+00, 1.4457e+00, -6.4502e-01, 1.5969e-01, -1.6762e-02),
    10: (-7.3855, -1.5586e-01, 8.0776e-02, 5.461e-02, -2.4861e-01, 3.3372e-01, -2.1827e-01, 7.5699e-02, -1.3435e-02, 9.6287e-04),
    11: (-1.0, -3.4525e-02, 8.1142e-02, -5.4632e-02, 2.9207e-02, -1.0392e-02, 2.2782e-03, -2.9715e-04, 2.1225e-05, -6.4073e-07),
    12: (0.0, -3.9064e-02, 1.5768e-02, -4.7892e-03, 7.2451e-04, -8.8806e-05, 1.7676e-05, -2.6319e-06, 1.9469e-07, -5.8269e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10852514B2/embodiment-5")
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
