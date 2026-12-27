"""US12468121B2/embodiment-10: wide-angle lens, 6 elements, 2.89 mm, f/2.07. Optiland 0.7.1.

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
EPD = 2.89 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.077, None),  # 1: stop
    (1.8422, 0.344, (1.545, 56.1)),
    (3.1903, -0.005, None),
    (INF, 0.18, None),
    (2.0929, 0.191, (1.587, 28.3)),  # 5
    (2.0963, 0.097, None),
    (INF, 0.048, None),
    (-528.7368, 0.629, (1.544, 56)),
    (-1.6657, 0.24, None),
    (-0.6619, 0.267, (1.686, 18.4)),  # 10
    (-1.1343, 0.03, None),
    (1.3652, 0.472, (1.544, 56)),
    (5.594, 0.202, None),
    (0.994, 0.296, (1.544, 56)),
    (0.6963, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.346, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (-2.70739, 3.3787329e-02, -1.16226089e-01, 2.94046615e-01, -4.67176799e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-8.70537, -1.38013268e-01, -1.19048981e-01, 7.81475257e-03, -2.21955561e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-40.2354, 1.46999558e-01, -1.5066568e+00, 1.69284439e+00, -1.2361087e+00, 5.96794789e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-21.3364, 1.85425941e-01, -8.55417316e-01, 6.68297885e-01, 1.59456324e-01, -2.97855226e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 2.69419568e-02, 1.50002409e-01, -3.99375116e-01, 3.10003163e-01, -1.00934204e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-2.30197, -8.87304872e-02, -7.44945505e-02, -2.91033831e-01, 1.69049572e+00, -2.46288753e+00, 1.48433493e+00, -3.19917825e-01, 0.0, 0.0, 0.0),
    10: (-0.999792, 8.76703173e-01, -2.92140391e+00, 7.72201349e+00, -1.53620517e+01, 2.61928814e+01, -3.50850206e+01, 3.26535594e+01, -1.9314547e+01, 6.49964945e+00, -9.48566564e-01),
    11: (-1.24109, 1.37669811e-01, -5.84938062e-01, 1.22431093e+00, -1.21780756e+00, 7.09586124e-01, -2.30997493e-01, 3.16076525e-02, 0.0, 0.0, 0.0),
    12: (-7.88685, 4.79006144e-02, -3.91665131e-02, -2.90181047e-02, 3.39962704e-02, -1.82620501e-02, 5.69313394e-03, -8.99334747e-04, 5.44102714e-05, 0.0, 0.0),
    13: (1.36679, 2.25115548e-01, -2.60258681e-01, 1.64236173e-01, -7.69308565e-02, 2.65263179e-02, -5.96333401e-03, 7.39143094e-04, -3.74135982e-05, 0.0, 0.0),
    14: (-3.42407, -3.66638491e-01, 2.5558453e-01, -9.51975615e-02, 9.11551575e-03, 1.14269803e-02, -6.64670564e-03, 1.71147571e-03, -2.37528162e-04, 1.72532227e-05, -5.16369244e-07),
    15: (-2.83492, -2.96389528e-01, 2.55946743e-01, -1.61552146e-01, 7.45369418e-02, -2.49738069e-02, 5.94349017e-03, -9.65310619e-04, 1.00546442e-04, -6.01112581e-06, 1.56284666e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468121B2/embodiment-10")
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
