"""US12730281B2/embodiment-11: camera lens, 5 elements, 15.26 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 15.26 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.441, None),  # 1: stop
    (6.6065, 1.25, (1.749, 35)),
    (-8.5286, 0.448, None),
    (-6.5992, 0.3, (1.587, 28.3)),
    (34.1627, 0.22, None),  # 5
    (-30.5135, 0.29, (1.639, 23.5)),
    (4.3741, 0.322, None),
    (12.5, 0.52, (1.566, 37.4)),
    (-10.4485, 0.04, None),
    (INF, 0.3, None),  # 10
    (33.3333, 15.9, (1.545, 56.1)),
    (28.5714, 0.376, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-2.23593, -5.0447018e-04, 5.7833844e-04, -1.2244163e-04, -1.0870022e-05, 8.6575782e-06, -1.7469044e-06, 1.6530189e-07, -7.0654504e-09, 6.8788236e-11, 0.0, 0.0),
    3: (2.60517, 3.37348e-03, 6.3669533e-03, -4.4126079e-03, 1.536372e-03, -3.3583205e-04, 4.7624731e-05, -4.2716176e-06, 2.2065419e-07, -5.0175025e-09, 0.0, 0.0),
    4: (-44.344, 4.8272615e-03, 3.0353694e-02, -3.6937927e-02, 2.221583e-02, -8.9537013e-03, 2.6111999e-03, -5.5383005e-04, 8.2998932e-05, -8.2897177e-06, 4.9304183e-07, -1.3166395e-08),
    5: (0.0, 2.6669357e-02, -5.7241762e-04, -1.2318481e-02, 3.3115498e-03, 2.1982566e-03, -1.8722585e-03, 6.6069338e-04, -1.366762e-04, 1.7202073e-05, -1.2247322e-06, 3.801035e-08),
    6: (0.0, -2.3628347e-02, 1.6321275e-02, -9.0823911e-03, 1.774126e-03, 1.8857121e-03, -1.715042e-03, 6.8263691e-04, -1.5715987e-04, 2.1521425e-05, -1.6308014e-06, 5.2836517e-08),
    7: (-4.70641, -5.5012654e-02, 4.9682124e-02, -3.3321537e-02, 1.7267957e-02, -5.8470928e-03, 1.1459633e-03, -1.0664394e-04, 9.7540043e-07, 3.6491952e-07, 0.0, 0.0),
    8: (0.0, -2.9636457e-02, 2.0126902e-02, -6.2351824e-03, -2.5301493e-03, 3.505686e-03, -1.5930991e-03, 3.7932099e-04, -4.7020244e-05, 2.390277e-06, 0.0, 0.0),
    9: (-9.36895, -3.3504694e-03, 3.0156045e-03, 1.9940955e-03, -3.6127657e-03, 2.3512861e-03, -8.4483483e-04, 1.771025e-04, -2.0212191e-05, 9.6834472e-07, 0.0, 0.0),
    12: (0.0, -2.2718915e-04, 1.9346689e-05, -1.5602335e-06, 4.0594186e-08, -1.5298984e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-11")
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
