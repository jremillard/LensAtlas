"""US12730281B2/embodiment-9: camera lens, 4 elements, 14.24 mm, f/2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.24 / 2.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.624, None),  # 1: stop
    (5.3405, 1.3, (1.806, 40.7)),
    (-10.6328, 0.153, None),
    (-11.4452, 0.3, (1.587, 28.3)),
    (13.1604, 0.194, None),  # 5
    (7.1898, 0.35, (1.669, 19.5)),
    (3.9053, 0.734, None),
    (-7.2361, 0.469, (1.544, 56)),
    (-9.4189, 0.136, None),
    (INF, 0.3, None),  # 10
    (INF, 14.0, (1.603, 60.6)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.336, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (-1.66042, 8.7086079e-04, -1.8321636e-04, 6.9753282e-05, -3.8309868e-05, 9.2730745e-06, -1.0021832e-06, 4.1733117e-08, 0.0, 0.0, 0.0),
    3: (2.57207, 8.0862753e-03, -2.9578154e-03, 9.4239256e-04, -1.7195407e-04, 1.8461528e-05, -1.1732748e-06, 3.785545e-08, 0.0, 0.0, 0.0),
    4: (-47.1008, 2.2530007e-02, -1.909103e-02, 1.1370441e-02, -4.1681412e-03, 9.9805382e-04, -1.5750018e-04, 1.5581848e-05, -8.610357e-07, 1.9871841e-08, 0.0),
    5: (10.7015, 2.8232284e-02, -4.5137745e-02, 3.6789468e-02, -1.6799848e-02, 4.4685469e-03, -6.6650181e-04, 4.1854842e-05, 1.9527553e-06, -4.5091634e-07, 1.9476471e-08),
    6: (1.36395, 1.2137066e-02, -4.8058838e-02, 5.156987e-02, -2.9194248e-02, 9.7777436e-03, -2.0003182e-03, 2.463296e-04, -1.6806174e-05, 4.8778896e-07, 0.0),
    7: (-0.607218, 2.8914525e-03, -2.8884924e-02, 3.8045036e-02, -2.483045e-02, 9.5230906e-03, -2.2396536e-03, 3.2273478e-04, -2.6515943e-05, 9.6012891e-07, 0.0),
    8: (-94.1011, -1.5467342e-02, 1.5431577e-02, -6.2464618e-03, 2.158533e-03, -7.0702776e-04, 1.9086149e-04, -3.3602465e-05, 3.2502883e-06, -1.3215777e-07, 0.0),
    9: (-99.0, -5.3045537e-04, 3.3113549e-03, 2.4527484e-03, -3.3523462e-03, 1.9312391e-03, -6.5702272e-04, 1.3449171e-04, -1.5326566e-05, 7.4562842e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-9")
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
