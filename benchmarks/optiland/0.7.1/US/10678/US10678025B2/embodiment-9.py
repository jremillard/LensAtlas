"""US10678025B2/embodiment-9: wide-angle lens, 7 elements, 3.12 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.12 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.94, 0.57, (1.534, 55.9)),  # 1
    (195198.126, 0.26, None),
    (1.903, 0.235, (1.669, 19.5)),
    (1.664, 0.202, None),
    (INF, 0.044, None),  # 5: stop
    (-24.308, 0.783, (1.544, 56)),
    (-1.368, 0.033, None),
    (4.338, 0.298, (1.66, 20.4)),
    (2.32, 0.586, None),
    (-2.077, 0.747, (1.544, 56)),  # 10
    (-0.886, 0.03, None),
    (-5.697, 0.415, (1.582, 30.2)),
    (925.455, 0.099, None),
    (2.327, 0.402, (1.535, 56.3)),
    (0.854, 0.55, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-16.969, 2.7193e-02, -5.6057e-03, 1.0661e-03, -1.1555e-04, -6.3321e-05, 1.0697e-05, 0.0),
    2: (19.966, 1.5003e-02, -8.463e-03, 1.9098e-03, -3.2022e-04, 2.7035e-05, 0.0, 0.0),
    3: (-7.158, -2.239e-02, -1.3238e-01, 7.5399e-02, 5.9118e-02, -3.2411e-02, 0.0, 0.0),
    4: (-4.9182, -1.3514e-02, -1.2278e-01, 8.7679e-02, 1.0898e-01, 0.0, 0.0, 0.0),
    6: (-98.569, -6.9936e-02, -9.307e-02, -1.5487e-02, -1.2516e-01, 0.0, 0.0, 0.0),
    7: (-0.81803, -5.8009e-02, 4.3729e-02, -2.7181e-01, 3.2952e-01, -2.0345e-01, 0.0, 0.0),
    8: (-2.4926, -1.3263e-01, 1.7276e-01, -2.348e-01, 2.0885e-01, -1.008e-01, 1.9903e-02, 0.0),
    9: (-9.702, -6.5712e-02, 9.1371e-02, -9.3258e-02, 5.881e-02, -1.9458e-02, 2.6783e-03, 0.0),
    10: (-3.1749, -8.9809e-02, 7.0873e-03, 1.0607e-01, -8.3344e-02, 3.4572e-02, -8.6613e-03, 9.9733e-04),
    11: (-3.4722, -2.1553e-01, 2.2741e-01, -1.7427e-01, 8.5816e-02, -1.2529e-02, -3.3488e-03, 8.6784e-04),
    12: (4.1183, 9.5993e-02, 5.0757e-03, -6.1478e-02, 4.2867e-02, -1.4393e-02, 2.4433e-03, -1.6743e-04),
    13: (-97.199, 1.467e-01, -1.0623e-01, 3.8692e-02, -8.8017e-03, 1.1833e-03, -8.2591e-05, 2.0661e-06),
    14: (-4.3875, -7.5928e-02, 2.2696e-02, -1.0933e-02, 4.0576e-03, -7.8123e-04, 7.3147e-05, -2.6703e-06),
    15: (-4.0393, -7.6894e-02, 3.3865e-02, -1.2281e-02, 2.7665e-03, -3.4995e-04, 2.2962e-05, -6.1305e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10678025B2/embodiment-9")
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
