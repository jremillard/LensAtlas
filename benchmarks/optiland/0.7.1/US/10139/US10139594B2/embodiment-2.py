"""US10139594B2/embodiment-2: miniature camera lens, 4 elements, 9.64 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.64 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.619, None),  # 1: stop
    (2.384, 0.911, (1.544, 55.9)),
    (11.16, 0.253, None),
    (-32.282, 1.988, (1.66, 20.4)),
    (7.711, 0.293, None),  # 5
    (INF, 0.47, None),
    (11.656, 0.86, (1.66, 20.4)),
    (15.098, 0.239, None),
    (-2.506, 0.43, (1.544, 55.9)),
    (-3.266, 1.489, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.285, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.033861, -7.0597e-04, 2.2146e-03, -7.58e-03, 7.9679e-03, -4.1037e-03, 1.0135e-03, -1.0083e-04),
    3: (29.059, 3.5811e-03, -1.3424e-02, 1.4773e-02, -7.4323e-03, 1.6127e-03, -1.2852e-04, 0.0),
    4: (-89.542, 2.4234e-03, 5.5133e-04, 1.4188e-03, -1.4242e-04, -2.6719e-04, 7.5007e-05, 0.0),
    5: (-10.587, 2.2458e-03, 5.6958e-03, 1.2075e-03, -7.4678e-04, 7.351e-04, 0.0, 0.0),
    7: (-73.43, -5.3695e-02, -2.8868e-03, -7.1278e-03, 2.5735e-03, -6.2017e-04, 1.8422e-04, 0.0),
    8: (68.441, -6.3598e-02, 1.6849e-02, -6.1093e-03, 1.183e-03, -1.1289e-04, 3.7518e-06, 0.0),
    9: (-0.57705, -1.119e-02, 5.8669e-02, -2.3853e-02, 3.9414e-03, -6.9098e-05, -5.2175e-05, 4.2396e-06),
    10: (-0.15298, 4.889e-03, 3.4486e-02, -1.9e-02, 6.1914e-03, -1.3064e-03, 1.5715e-04, -7.9016e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-2")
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
