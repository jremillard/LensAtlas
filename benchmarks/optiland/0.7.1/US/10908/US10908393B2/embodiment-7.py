"""US10908393B2/embodiment-7: wide-angle lens, 7 elements, 2.58 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.58 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.787, 0.25, (1.559, 40.4)),  # 1
    (3.736, 0.778, None),
    (8.543, 0.382, (1.639, 23.5)),
    (30.976, 0.851, None),
    (INF, -0.281, None),  # 5: stop
    (1.964, 0.707, (1.543, 56.5)),
    (-2.75, 0.396, None),
    (20.938, 0.2, (1.671, 19.5)),
    (2.754, 0.135, None),
    (3.021, 0.288, (1.543, 56.5)),  # 10
    (2.735, 0.475, None),
    (-4.022, 0.477, (1.543, 56.5)),
    (-0.756, 0.185, None),
    (7.139, 0.278, (1.582, 30.2)),
    (0.903, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.67, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-68.054, 1.4643e-01, -1.4438e-01, 1.0742e-01, -5.9331e-02, 2.2586e-02, -5.5307e-03, 7.9451e-04, -5.5944e-05, 1.1243e-06),
    2: (4.5345, 1.6595e-01, -1.2991e-03, -4.2241e-01, 9.8067e-01, -1.212e+00, 8.8862e-01, -3.8419e-01, 8.9587e-02, -8.6265e-03),
    3: (-6.0692, -1.0085e-01, 4.8996e-02, -1.5049e-01, 2.4051e-01, -2.3187e-01, 1.3565e-01, -4.4992e-02, 7.7272e-03, -5.4058e-04),
    4: (9.6912, -1.211e-01, 8.4248e-02, -1.8938e-01, 3.4807e-01, -3.8774e-01, 2.5757e-01, -9.1084e-02, 1.2176e-02, 7.0121e-04),
    6: (-4.5712, 3.6821e-02, -2.6662e-02, 3.8997e-02, -4.4109e-02, 1.7611e-02, 1.8106e-02, -6.8535e-03, -1.6123e-02, 1.0188e-02),
    7: (-0.98879, 9.8167e-03, -5.5611e-02, 7.2976e-02, -4.8491e-02, 2.1606e-03, 3.043e-02, -4.0016e-03, -2.7838e-02, 1.6019e-02),
    8: (76.113, 1.0994e-01, -4.159e-01, 4.6643e-01, -2.5845e-01, 3.3776e-02, 3.7013e-02, -5.9501e-03, -1.1235e-02, 4.5891e-03),
    9: (3.5365, 2.0626e-01, -9.3714e-01, 2.5696e+00, -5.4146e+00, 8.0722e+00, -7.9958e+00, 4.955e+00, -1.7353e+00, 2.6178e-01),
    10: (-31.923, 1.0922e-01, -7.5563e-01, 1.9147e+00, -2.5619e+00, 1.7708e+00, -1.4414e-01, -6.88e-01, 4.5572e-01, -9.5236e-02),
    11: (-21.927, -9.3281e-03, -2.1461e-01, 6.6466e-02, 6.5822e-01, -1.3925e+00, 1.391e+00, -7.6204e-01, 2.2387e-01, -2.8692e-02),
    12: (-89.997, -1.935e-01, 1.0886e+00, -2.5664e+00, 3.7474e+00, -3.6245e+00, 2.3452e+00, -9.8881e-01, 2.4639e-01, -2.7486e-02),
    13: (-4.934, -2.6849e-01, 1.1722e+00, -2.2084e+00, 2.5868e+00, -1.8792e+00, 8.3154e-01, -2.1587e-01, 2.9684e-02, -1.6111e-03),
    14: (8.2971, 1.9188e-01, -3.9218e-01, 3.4581e-01, -1.8788e-01, 6.7209e-02, -1.5795e-02, 2.3348e-03, -1.9637e-04, 7.1613e-06),
    15: (-6.8185, 2.0656e-02, -9.0751e-02, 7.2072e-02, -3.2353e-02, 8.994e-03, -1.5563e-03, 1.6101e-04, -9.0083e-06, 2.0621e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-7")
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
