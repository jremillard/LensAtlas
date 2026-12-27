"""US12710621B2/embodiment-5: wide-angle lens, 4 elements, 1.97 mm, f/2.42. Optiland 0.7.1.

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
EPD = 1.97 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.121, None),  # 1: stop
    (0.7307, 0.295, (1.497, 81.6)),
    (1.9327, 0.068, None),
    (INF, 0.1, None),
    (-3.4446, 0.145, (1.669, 19.5)),  # 5
    (-4.5936, 0.138, None),
    (-1.4054, 0.26, (1.544, 56)),
    (-0.7764, 0.16, None),
    (INF, 0.47, None),
    (7.6441, 0.23, (1.544, 56)),  # 10
    (0.8067, 0.399, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, -5.58115269e-01, 3.03997635e+01, -7.60552541e+02, 1.08336534e+04, -8.95697172e+04, 4.21133504e+05, -1.02565374e+06, 9.71127437e+05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.46567916e-01, 1.42805803e+01, -5.37453966e+02, 1.0624348e+04, -1.26279572e+05, 8.79768008e+05, -3.31641062e+06, 5.20020525e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.39254403e+00, 2.62038442e+01, -1.41065691e+03, 4.09265117e+04, -7.41873631e+05, 8.62223448e+06, -6.40113404e+07, 2.92330165e+08, -7.44810938e+08, 8.06172769e+08, 0.0, 0.0, 0.0),
    6: (0.0, -6.11964604e-01, -4.05531618e+00, 1.22215973e+02, -2.64079511e+03, 4.19539366e+04, -4.63771717e+05, 3.51230693e+06, -1.75846475e+07, 5.49760255e+07, -9.62059967e+07, 7.13124287e+07, 0.0, 0.0),
    7: (0.0, -3.56937768e-01, 5.21562694e+00, -7.52719987e+01, 7.3386369e+02, -4.09440524e+03, 1.89718086e+04, -8.11410292e+04, 2.54110972e+05, -4.8704265e+05, 5.03535994e+05, -2.15234294e+05, 0.0, 0.0),
    8: (-1.0, -6.6827191e-01, 1.99303005e+01, -3.80051486e+02, 4.56638529e+03, -3.5493686e+04, 1.86879828e+05, -6.76996543e+05, 1.69731575e+06, -2.93543801e+06, 3.4370936e+06, -2.60273979e+06, 1.15079297e+06, -2.25698645e+05),
    10: (-1.0, -2.14651323e+00, 5.85349008e+00, -1.36080081e+01, 2.59442797e+01, -3.66886827e+01, 3.7883494e+01, -2.85232247e+01, 1.54480115e+01, -5.83426172e+00, 1.45200808e+00, -2.13299427e-01, 1.39764096e-02, 0.0),
    11: (-1.0, -2.33646624e+00, 6.77615039e+00, -1.61409196e+01, 2.84795365e+01, -3.64050729e+01, 3.3484707e+01, -2.19975801e+01, 1.01633274e+01, -3.20175428e+00, 6.470259e-01, -7.32801484e-02, 2.94892379e-03, 1.03793663e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-5")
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
