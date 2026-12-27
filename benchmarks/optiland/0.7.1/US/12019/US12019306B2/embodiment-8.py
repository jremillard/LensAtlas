"""US12019306B2/embodiment-8: wide-angle lens, 6 elements, 2.16 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.16 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.4001, 0.395, (1.544, 56)),  # 1
    (5.185, 0.79, None),
    (INF, -0.384, None),
    (1.7416, 0.448, (1.614, 25.6)),
    (2.96, 0.521, None),  # 5
    (INF, -0.04, None),  # 6: stop
    (3.1226, 0.849, (1.544, 56)),
    (-1.9996, -0.169, None),
    (INF, 0.347, None),
    (-7.1248, 0.3, (1.669, 19.5)),  # 10
    (8.1704, 0.429, None),
    (-7.8133, 0.815, (1.544, 56)),
    (-0.7328, 0.035, None),
    (2.092, 0.375, (1.566, 37.4)),
    (0.6122, 0.9, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-22.1574, 1.64691802e-01, -1.6838799e-01, 1.38006998e-01, -8.6561715e-02, 4.09390581e-02, -1.43231001e-02, 3.6256434e-03, -6.43147449e-04, 7.56605346e-05, -5.29367139e-06, 1.665403e-07, 0.0, 0.0, 0.0),
    2: (-3.38723, 3.65477283e-01, -4.35746882e-01, 5.9862214e-01, -9.72393834e-01, 1.48078363e+00, -1.61106198e+00, 1.13742288e+00, -4.85654835e-01, 1.11665448e-01, -1.04176171e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-0.66326, 2.31670045e-02, 3.7019147e-02, -3.28462316e-01, 1.29274361e+00, -2.40855118e+00, 2.51063041e+00, -1.36296328e+00, 2.90560007e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-11.3231, 1.53125629e-01, -2.80757083e-01, 2.27279448e+00, -8.49030101e+00, 1.90504058e+01, -2.45187589e+01, 1.68493818e+01, -4.87070531e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.697579, 5.01705035e-03, 3.92673835e-02, -3.95114497e-01, 1.04201797e+00, -1.72677399e+00, 8.55565813e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-5.04896, -2.67919688e-01, 2.31950764e-01, -2.90299052e-01, 1.5094083e-01, -1.96762415e-01, 2.00826776e-01, -1.369246e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-11.3639, -4.24177401e-01, 4.51711933e-01, -2.86373946e-01, 3.56000527e-01, -1.27907371e+00, 2.2082589e+00, -1.94242808e+00, 6.99840532e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (15.7802, -2.43980912e-01, 1.67908726e-01, 3.07954957e-01, -1.29249461e+00, 2.74416193e+00, -4.01645392e+00, 4.14611831e+00, -2.95401966e+00, 1.38175914e+00, -3.82185383e-01, 4.75356967e-02, 0.0, 0.0, 0.0),
    12: (1.08791, 8.29185841e-02, 2.25439306e-02, -2.91837655e-01, 5.96252536e-01, -6.55129775e-01, 4.30757405e-01, -1.59888105e-01, 1.80428795e-02, 1.13269909e-02, -5.71555804e-03, 1.07898439e-03, -7.71562761e-05, 0.0, 0.0),
    13: (-5.0918, -7.93205228e-02, 2.11918424e-01, -1.55253122e-01, -1.92020781e-01, 5.82858263e-01, -6.43114935e-01, 4.14742174e-01, -1.73847805e-01, 4.89406012e-02, -9.21116851e-03, 1.11310426e-03, -7.80860052e-05, 2.41519336e-06, 0.0),
    14: (-1.0, -1.3170809e-01, 1.49345383e-01, -2.40310705e-01, 2.36435934e-01, -1.48228731e-01, 6.3786479e-02, -1.96332565e-02, 4.40232996e-03, -7.20769235e-04, 8.51652995e-05, -7.06100451e-06, 3.89092517e-07, -1.27768716e-08, 1.88907004e-10),
    15: (-5.07862, -3.32646287e-02, 4.56199221e-02, -8.10008801e-02, 7.64613486e-02, -4.51161619e-02, 1.82269623e-02, -5.26456804e-03, 1.10720238e-03, -1.69954656e-04, 1.88234404e-05, -1.46271743e-06, 7.55342661e-08, -2.32377528e-09, 3.21760083e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-8")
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
