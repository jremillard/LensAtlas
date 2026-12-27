"""US12710621B2/embodiment-7: wide-angle lens, 4 elements, 1.85 mm, f/2.42. Optiland 0.7.1.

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
EPD = 1.85 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.079, None),  # 1: stop
    (0.871, 0.203, (1.749, 35)),
    (1.448, 0.076, None),
    (INF, 0.091, None),
    (-2.689, 0.131, (1.669, 19.5)),  # 5
    (-11.2953, 0.086, None),
    (-3.5405, 0.199, (1.544, 56)),
    (-1.2409, 0.267, None),
    (INF, 0.46, None),
    (0.82, 0.308, (1.544, 56)),  # 10
    (0.7609, 0.35, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.155, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, -3.20123771e-01, 1.90394525e+01, -3.90471918e+02, 4.55680376e+03, -2.89812853e+04, 8.22098467e+04, 1.03589917e+04, -3.8982564e+05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 6.28313732e-01, -3.312764e+01, 9.23223913e+02, -1.5734139e+04, 1.63570689e+05, -1.03231784e+06, 3.63347602e+06, -5.52489509e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.63696069e+00, -2.59650948e+00, 5.42083443e+02, -1.8157875e+04, 3.02056944e+05, -3.01856688e+06, 1.9153247e+07, -7.77751114e+07, 1.91756202e+08, -2.27078429e+08, 0.0, 0.0, 0.0),
    6: (0.0, -1.80851638e+00, 2.05408349e+01, -3.3885369e+02, 4.25323808e+03, -3.41117022e+04, 1.06341078e+05, 8.02522563e+05, -1.01278757e+07, 4.57111464e+07, -9.7790717e+07, 8.20070609e+07, 0.0, 0.0),
    7: (0.0, -1.31052147e+00, -4.00420456e+00, 4.20471293e+02, -8.70558288e+03, 1.03923118e+05, -8.03440862e+05, 4.15605365e+06, -1.42413202e+07, 3.08654861e+07, -3.81338809e+07, 2.03853596e+07, 0.0, 0.0),
    8: (-1.0, -2.79162891e+00, 9.73240606e+01, -2.53654112e+03, 4.27171563e+04, -4.83086824e+05, 3.79728467e+06, -2.11368792e+07, 8.3788005e+07, -2.34732173e+08, 4.53563637e+08, -5.74465197e+08, 4.28835334e+08, -1.4290492e+08),
    10: (-1.0, -8.53797757e-01, 3.26752559e+00, -1.37611e+01, 3.37576137e+01, -5.21797923e+01, 5.43201476e+01, -3.94126051e+01, 2.02037311e+01, -7.29514733e+00, 1.81606767e+00, -2.96758482e-01, 2.86525806e-02, -1.23884036e-03),
    11: (-1.0, -4.19557178e-01, 4.9118284e-01, -2.22034686e+00, 5.00711778e+00, -6.33587505e+00, 5.11122951e+00, -2.79437431e+00, 1.06050472e+00, -2.78441431e-01, 4.89403464e-02, -5.32428453e-03, 2.99678087e-04, -4.980456e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-7")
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
