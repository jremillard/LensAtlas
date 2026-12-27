"""US10012818B2/embodiment-2: miniature camera lens, 7 elements, 6.866 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.866 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.851630905, 0.89, (1.544, 55.96)),  # 1
    (8.233372206, 0.271, None),
    (INF, 0.1, None),  # 3: stop
    (4.521548095, 0.3, (1.642, 22.46)),
    (3.554144156, 0.145, None),  # 5
    (34.633913661, 0.699, (1.544, 55.96)),
    (-6.342364677, 0.571, None),
    (-11.462058726, 0.576, (1.544, 55.96)),
    (-7.181145258, 0.566, None),
    (-2.111177926, 0.981, (1.642, 22.46)),  # 10
    (-2.475663012, 0.1, None),
    (5.763430815, 1.12, (1.544, 55.96)),
    (-36.840126943, 0.943, None),
    (-5.153556464, 0.605, (1.584, 29.89)),
    (7.343846506, 0.379, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2883033, 3.149442e-04, -7.543607e-05, 1.049417e-04, -4.093723e-05, 2.981482e-06, 2.650799e-06, -4.502915e-07),
    2: (-55.65701, -3.177199e-04, -7.032026e-04, 1.46193e-04, 1.491446e-04, -5.0594e-05, 2.191527e-06, 3.170524e-07),
    4: (-16.05591, -2.956637e-02, -7.461303e-03, 4.951085e-03, -6.428579e-04, -6.516513e-05, 3.415344e-07, -1.357699e-07),
    5: (-2.507493, -2.891163e-02, -2.165909e-03, 3.287594e-03, -9.658007e-04, 3.225712e-05, 4.826591e-07, -1.415283e-07),
    6: (64.42671, 1.047886e-02, -3.396153e-04, -4.73551e-04, -4.217957e-04, 1.018407e-04, -2.570824e-06, 1.559439e-07),
    7: (8.715892, -1.749146e-03, -8.125909e-04, 1.695327e-03, -8.317878e-04, 1.537589e-04, 1.293382e-07, 6.548437e-07),
    8: (19.94502, -2.148024e-02, -9.136821e-04, -1.961396e-04, -1.36899e-04, -2.277617e-05, 4.308811e-06, 1.749991e-06),
    9: (6.733187, -1.381393e-02, -1.072175e-03, 3.484396e-05, -9.223228e-05, 3.527322e-06, -1.22843e-06, 6.344795e-07),
    10: (-0.2841276, 2.596866e-02, -4.62644e-03, 1.021152e-03, -1.196891e-04, 1.300193e-05, -4.78003e-07, 8.477839e-08),
    11: (-0.5506614, 1.170244e-02, -2.389653e-03, 5.147219e-04, -4.707728e-05, 3.462681e-06, -1.456886e-07, 7.4285e-10),
    12: (-2.791724, -1.109855e-02, 1.706709e-03, -2.139873e-04, 1.252946e-05, -3.626117e-07, 6.40429e-09, -7.824e-11),
    13: (55.85158, -9.445174e-03, 2.920741e-03, -3.836465e-04, 2.476237e-05, -8.484986e-07, 1.486187e-08, -1.0727e-10),
    14: (-0.04956874, -5.097515e-03, 1.553833e-03, -1.633722e-04, 9.889085e-06, -3.36924e-07, 5.9806e-09, -4.319e-11),
    15: (-7.104304, -5.035579e-03, 4.205658e-04, -2.902712e-05, 1.304532e-06, -3.629816e-08, 5.5147e-10, -3.58e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012818B2/embodiment-2")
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
