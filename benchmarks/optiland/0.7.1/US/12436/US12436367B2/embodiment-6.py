"""US12436367B2/embodiment-6: wide-angle lens, 6 elements, 3.16 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.16 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.11, None),  # 1: stop
    (2.2508, 0.846, (1.545, 56.1)),
    (-5.0593, 0.027, None),
    (INF, 0.003, None),
    (11.7364, 0.2, (1.686, 18.4)),  # 5
    (3.0987, 0.226, None),
    (2.7881, 0.239, (1.566, 37.4)),
    (2.7522, 0.315, None),
    (-3.0313, 0.458, (1.544, 56)),
    (-3.1252, 0.03, None),  # 10
    (1.4359, 0.386, (1.544, 56)),
    (7.5166, 0.352, None),
    (3.0442, 0.299, (1.534, 56)),
    (0.9713, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (2.41297, -6.80123838e-02, 1.034917471e-02, -1.683153346e-01, 1.300223271e-01, 3.144445332e-01, -8.143317989e-01, 4.970780599e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-61.2475, 1.599998903e-02, -4.042522709e-01, -7.072357881e-01, 4.639284038e+00, -7.492533842e+00, 4.973098752e+00, -1.105761293e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (9.84312, 1.610372802e-01, -3.5864093e-01, -7.074389012e-01, 3.264908958e+00, -3.886975232e+00, 1.550787867e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-24.7843, 9.109997426e-02, 2.604032748e-01, -1.320998001e+00, 2.324007784e+00, -1.873867965e+00, 5.90402638e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-10.416, -3.198459713e-01, 4.876458582e-01, -2.35649645e+00, 8.105555539e+00, -1.539544384e+01, 1.54076269e+01, -7.291000505e+00, 1.213164088e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.288614, -1.472694602e-01, -5.698048447e-01, 2.146219075e+00, -5.340821773e+00, 8.848557058e+00, -9.217719507e+00, 5.332878922e+00, -1.263512332e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-8.19701, 2.922570019e-01, -3.957343813e-01, 2.169172561e-01, -4.185932657e-01, 1.300793638e+00, -2.041090186e+00, 1.598068779e+00, -5.922514426e-01, 8.005416239e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0660641, -1.375739864e-01, -2.174816144e-01, 2.275876071e+00, -7.387438804e+00, 1.347738614e+01, -1.537160951e+01, 1.128398414e+01, -5.29485379e+00, 1.526513547e+00, -2.451799318e-01, 1.671102016e-02, 0.0, 0.0, 0.0),
    11: (-1.0, -1.099352829e-01, -8.403205856e-02, 4.08567061e-02, -5.038708675e-02, 9.91305098e-02, -1.134838155e-01, 7.05524207e-02, -2.383013123e-02, 4.194531653e-03, -3.227346025e-04, 4.625943948e-06, 0.0, 0.0, 0.0),
    12: (-4.90039, 4.784190741e-01, -1.201913928e+00, 1.521735779e+00, -1.35890998e+00, 8.994428013e-01, -4.292362664e-01, 1.422785909e-01, -3.159971523e-02, 4.478388812e-03, -3.699622403e-04, 1.440347594e-05, -1.082515311e-07, 0.0, 0.0),
    13: (-0.890807, -3.855471008e-01, -8.101713302e-02, 1.557121622e-01, 2.371263439e-01, -4.246662263e-01, 2.984977996e-01, -1.254396142e-01, 3.507905696e-02, -6.752906328e-03, 8.913140265e-04, -7.751088143e-05, 4.024966188e-06, -9.612511657e-08, 1.191928297e-10),
    14: (-1.03669, -6.499478807e-01, 5.406596004e-01, -3.766966348e-01, 2.50855472e-01, -1.493919039e-01, 7.166040952e-02, -2.65448888e-02, 7.483740314e-03, -1.580650436e-03, 2.439005845e-04, -2.646934619e-05, 1.901693319e-06, -8.082934079e-08, 1.533795839e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436367B2/embodiment-6")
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
