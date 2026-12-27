"""US10509202B2/embodiment-7: wide-angle lens, 6 elements, 1.28 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 1.28 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (-35.296, 1.009, (1.517, 64.2)),  # 1
    (3.661, 0.659, None),
    (3.034, 0.376, (1.544, 55.9)),
    (0.919, 0.618, None),
    (1.81, 0.858, (1.66, 20.4)),  # 5
    (-11.112, 0.772, None),
    (-1.505, 0.478, (1.544, 55.9)),
    (-1.332, 0.108, None),
    (2.473, 0.452, (1.639, 23.5)),
    (3.979, 0.141, None),  # 10
    (INF, 0.61, None),  # 11: stop
    (5.763, 1.567, (1.639, 23.5)),
    (-1.619, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.569, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-33.104, -2.2879e-03, 6.6302e-03, -6.8821e-04, -3.3723e-04, 8.9467e-05, -6.0389e-06, 0.0),
    4: (-1.5403, -9.4075e-02, 4.9064e-02, -2.2525e-02, 7.7969e-03, -1.5247e-03, 1.1793e-04, 0.0),
    5: (-3.4597, 3.2668e-02, -4.167e-02, 3.1074e-03, 7.1009e-03, -2.0043e-03, 1.316e-04, 0.0),
    6: (-7.5463, 1.2156e-02, -9.325e-03, 8.5529e-05, 3.557e-03, -6.5129e-04, 0.0, 0.0),
    7: (-0.45139, 1.1153e-01, -7.9379e-02, 6.1826e-02, -3.1777e-02, 9.7868e-03, -1.1953e-03, 0.0),
    8: (-2.9996, -1.3037e-02, -1.0828e-02, 9.1921e-03, -2.1094e-03, -1.4733e-04, 1.7112e-04, 0.0),
    9: (-5.5098, -4.651e-02, 1.4634e-02, -1.5646e-03, 3.5707e-02, 7.9219e-02, 1.392e-01, 0.0),
    10: (-68.051, -1.184e-01, 2.8791e-02, -4.0969e-02, 2.9694e-01, 1.0157e+00, 7.2507e+00, 0.0),
    12: (-82.722, -2.0504e-01, 1.4526e+00, -7.8172e+00, 2.1635e+01, -3.376e+01, 2.7788e+01, -9.3789e+00),
    13: (-2.0588, -5.8776e-02, 2.3778e-01, -4.6575e-01, 4.5901e-01, -2.697e-01, 8.6744e-02, -1.1636e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10509202B2/embodiment-7")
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
