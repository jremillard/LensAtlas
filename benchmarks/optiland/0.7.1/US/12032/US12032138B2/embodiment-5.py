"""US12032138B2/embodiment-5: miniature camera lens, 5 elements, 1.699 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 3
EPD = 1.699 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.846040416, 0.273, (1.671, 19.23)),  # 1
    (-2.235234539, 0.475, None),
    (INF, 0.051, None),  # 3: stop
    (29.44206849, 0.442, (1.535, 55.69)),
    (-1.308272358, 0.108, None),  # 5
    (-1.607600287, 0.23, (1.671, 19.23)),
    (-3.55529651, 0.13, None),
    (-1.387577381, 0.761, (1.535, 55.69)),
    (-0.520817908, 0.025, None),
    (0.75493318, 0.25, (1.635, 23.96)),  # 10
    (0.395849238, 0.435, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-19.00997, 1.564708e-01, -2.242805e-01, 2.512697e-01, -1.880483e-01, 9.285718e-02, -3.170524e-02, 8.542867e-03, -1.806959e-03, 1.979542e-04),
    2: (-14.71919, 1.90483e-01, -3.853429e-01, 5.696561e-01, -5.341804e-01, 3.000943e-01, -9.091671e-02, 1.138134e-02, 0.0, 0.0),
    4: (-1033.305, 2.011675e-01, -1.564352e+01, 3.933286e+02, -6.958934e+03, 8.354465e+04, -6.651612e+05, 3.321211e+06, -9.362658e+06, 1.129261e+07),
    5: (-7.041563, -8.957128e-01, -2.509766e-01, -1.824161e+01, 2.514395e+02, -1.481814e+03, 4.067976e+03, -4.478825e+03, 0.0, 0.0),
    6: (-3.64522, -8.538494e-01, 6.688766e-01, -2.628997e+01, 2.475229e+02, -1.127629e+03, 2.377048e+03, -2.445233e+02, -7.360057e+03, 8.585436e+03),
    7: (11.78327, -1.487063e-01, -7.896078e-02, -1.04742e-01, 5.002483e-02, 1.780568e-01, 7.58008e-01, 0.0, 0.0, 0.0),
    8: (-2.864965, 3.960476e-02, -2.055525e-01, -1.194354e-01, 4.417411e-02, 1.931254e-01, 3.170186e-01, 0.0, 0.0, 0.0),
    9: (-2.822566, -3.578945e-01, -6.238399e-01, 3.579659e+00, -8.221721e+00, 1.008352e+01, -6.000051e+00, 1.363291e+00, 0.0, 0.0),
    10: (-4.294774, -2.267097e-01, 1.392747e-01, -1.549157e-01, 1.614623e-01, -9.58677e-02, 2.805413e-02, -3.149669e-03, 0.0, 0.0),
    11: (-3.223963, -2.017088e-01, 1.018774e-01, -3.822215e-02, 9.396409e-03, -1.472675e-03, 8.290946e-06, 2.621846e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12032138B2/embodiment-5")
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
