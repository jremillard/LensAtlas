"""US10948695B2/embodiment-3: miniature camera lens, 7 elements, 4.3 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.3 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1: stop
    (2.185, 0.607, (1.545, 56)),
    (5.317, 0.03, None),
    (2.543, 0.23, (1.66, 20.4)),
    (1.682, 0.14, None),  # 5
    (2.408, 0.602, (1.544, 55.9)),
    (18.517, 0.1, None),
    (INF, 0.277, None),
    (-131.778, 0.298, (1.66, 20.4)),
    (35.83, 0.28, None),  # 10
    (-5.247, 0.464, (1.566, 37.4)),
    (-2.833, 0.05, None),
    (2.907, 0.376, (1.66, 20.4)),
    (2.858, 0.747, None),
    (-19.354, 0.374, (1.544, 55.9)),  # 15
    (2.531, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.040929, -9.3955e-04, -9.2901e-03, 1.5815e-03, -1.7775e-03, 3.0256e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-54.796, 5.536e-02, -8.1068e-02, 4.8725e-02, -1.6274e-02, 1.9837e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-0.54204, -8.4173e-02, 4.964e-02, -4.7879e-02, 4.0657e-02, -1.6662e-02, 2.5021e-03, 0.0, 0.0, 0.0),
    5: (-0.68771, -1.3661e-01, 1.1556e-01, -8.6585e-02, 4.4811e-02, -1.077e-02, 9.973e-04, 0.0, 0.0, 0.0),
    6: (-13.589, 7.5828e-02, -8.0399e-02, 9.3166e-02, -7.9941e-02, 3.9663e-02, -7.4806e-03, 0.0, 0.0, 0.0),
    7: (-1.0, -2.4508e-02, 3.4127e-04, -2.8048e-03, 5.9263e-04, -1.8758e-04, 1.0607e-04, 0.0, 0.0, 0.0),
    9: (-1.0, -1.1973e-01, 3.5707e-02, -9.8634e-02, 1.3436e-01, -8.3328e-02, 2.3937e-02, -2.3326e-03, 0.0, 0.0),
    10: (-90.0, -9.834e-02, 3.7512e-02, -1.25e-01, 1.4065e-01, -6.8158e-02, 1.0638e-02, 2.138e-03, -6.3511e-04, 0.0),
    11: (-89.322, -2.871e-02, 1.6525e-01, -3.9014e-01, 4.3859e-01, -3.3881e-01, 1.7529e-01, -5.3746e-02, 6.2394e-03, 4.0121e-04),
    12: (-6.3825, -2.0814e-01, 8.0193e-01, -1.6612e+00, 2.1291e+00, -1.7975e+00, 9.8922e-01, -3.4094e-01, 6.6654e-02, -5.6102e-03),
    13: (-55.051, -8.6352e-02, 2.6129e-01, -7.0352e-01, 9.6985e-01, -8.5174e-01, 4.9612e-01, -1.8744e-01, 4.1586e-02, -4.1072e-03),
    14: (-15.387, -6.2695e-02, 5.9448e-02, -1.2014e-01, 1.1594e-01, -6.5205e-02, 2.2838e-02, -4.8977e-03, 5.8578e-04, -2.9785e-05),
    15: (-17.122, -2.0165e-01, 1.0916e-01, -1.3026e-02, -5.4953e-02, 4.9991e-02, -1.9801e-02, 4.1225e-03, -4.4121e-04, 1.9195e-05),
    16: (-11.891, -1.3442e-01, 9.9348e-02, -5.9722e-02, 2.2989e-02, -5.7146e-03, 9.3299e-04, -9.8265e-05, 6.0824e-06, -1.6795e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948695B2/embodiment-3")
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
