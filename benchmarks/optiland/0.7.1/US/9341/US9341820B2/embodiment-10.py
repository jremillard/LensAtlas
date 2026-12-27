"""US9341820B2/embodiment-10: miniature camera lens, 5 elements, 8.36 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.36 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.032, None),  # 1: stop
    (5.14, 2.495, (1.544, 55.9)),
    (-13.006, 0.675, None),
    (-3.453, 0.5, (1.639, 23.5)),
    (-35.979, 0.602, None),  # 5
    (-2.969, 0.877, (1.57, 40)),
    (-2.483, 0.1, None),
    (2.755, 1.145, (1.639, 23.5)),
    (1.802, 0.141, None),
    (2.827, 2.706, (1.544, 55.9)),  # 10
    (8.911, 1.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.035, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0576, 2.2615e-03, -8.3279e-05, -3.3604e-07, 1.2613e-07, -6.0907e-08, 4.7826e-09, -1.9154e-10),
    3: (-46.156, 1.3207e-03, -2.2269e-04, -1.9315e-05, 2.6321e-06, -5.7185e-08, -4.9423e-09, 2.0235e-10),
    4: (-6.9174, 8.0709e-03, -2.4903e-03, 3.4462e-04, -3.3055e-05, 1.9571e-06, -5.0622e-08, 9.7859e-11),
    5: (-50.0, 4.2242e-03, -1.7645e-03, 1.4842e-04, 1.5008e-06, -9.6253e-07, 4.9142e-08, -4.083e-10),
    6: (-7.289, -1.6151e-02, 4.9827e-03, -7.704e-04, 8.1725e-05, -5.2636e-06, 1.5415e-07, -6.644e-10),
    7: (-5.6125, -9.3734e-03, 2.862e-03, -2.837e-04, 8.5416e-06, 1.5802e-06, -2.0568e-07, 7.0715e-09),
    8: (-2.7161, -3.7064e-03, 2.3848e-04, -4.0129e-05, -1.6591e-05, 2.9199e-06, -3.2716e-08, -1.102e-08),
    9: (-4.9386, 2.5436e-03, 2.9722e-03, -1.8309e-03, 3.793e-04, -3.0625e-05, 3.7897e-07, 3.8741e-08),
    10: (-2.3172, -2.0893e-02, 1.7072e-02, -6.4662e-03, 1.4417e-03, -1.8181e-04, 1.2134e-05, -3.374e-07),
    11: (-0.91376, 8.116e-03, 3.925e-04, -1.4665e-04, 1.6024e-04, -6.4921e-05, 1.2488e-05, -8.6998e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9341820B2/embodiment-10")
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
