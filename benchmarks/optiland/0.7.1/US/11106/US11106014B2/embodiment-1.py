"""US11106014B2/embodiment-1: miniature camera lens, 9 elements, 4.37 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.37 / 1.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.435, None),  # 1: stop
    (2.977, 0.625, (1.529, 45.4)),
    (-60.625, 0.015, None),
    (2.325, 0.212, (1.701, 15.8)),
    (1.67, 0.292, None),  # 5
    (INF, 0.064, None),
    (2.907, 0.235, (1.701, 15.8)),
    (2.477, 0.154, None),
    (10.397, 0.214, (1.614, 26)),
    (-215.007, 0.041, None),  # 10
    (577.696, 0.351, (1.511, 56.8)),
    (-13.297, 0.036, None),
    (-13.576, 0.712, (1.493, 61.2)),
    (-4.625, 0.092, None),
    (-2.082, 0.335, (1.614, 26)),  # 15
    (-2.695, 0.015, None),
    (1.577, 0.446, (1.516, 48)),
    (2.372, 0.734, None),
    (1.774, 0.372, (1.516, 48)),
    (1.119, 0.5, None),  # 20
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.567, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.0612, -2.7002e-03, -3.0946e-03, 9.9028e-04, -8.945e-04, 3.7105e-04, -9.3489e-05, 0.0, 0.0, 0.0),
    3: (-90.0, 2.2434e-02, -1.7519e-02, 5.0204e-03, 3.6604e-03, -2.8381e-03, 5.6275e-04, 0.0, 0.0, 0.0),
    4: (-13.319, 2.3519e-02, -6.1898e-02, 2.5986e-02, 2.8854e-03, -5.3608e-03, 1.2717e-03, 0.0, 0.0, 0.0),
    5: (-4.4188, -4.1772e-02, 3.1773e-02, -6.7094e-02, 5.3709e-02, -2.0893e-02, 3.3168e-03, 0.0, 0.0, 0.0),
    7: (-0.44406, -1.1289e-01, 4.555e-02, -1.552e-02, -2.1486e-02, 1.3536e-02, -2.3139e-03, 0.0, 0.0, 0.0),
    8: (-2.83, -1.3273e-01, 6.8582e-02, -4.7204e-02, 1.7938e-02, -6.9968e-04, -5.9872e-04, 0.0, 0.0, 0.0),
    9: (17.597, -6.3898e-02, -3.5503e-03, -8.6764e-03, 2.4778e-02, -1.0297e-02, 1.2694e-03, 0.0, 0.0, 0.0),
    12: (50.154, 5.9091e-02, -1.877e-01, 2.0355e-01, -1.0737e-01, 2.8068e-02, -2.9037e-03, 0.0, 0.0, 0.0),
    13: (52.032, 7.954e-02, -1.8898e-01, 2.001e-01, -1.0834e-01, 2.8649e-02, -2.8743e-03, -1.6039e-05, 0.0, 0.0),
    14: (0.53332, -1.9563e-01, 1.8283e-01, -1.1077e-01, 4.8098e-02, -1.4105e-02, 2.2294e-03, -1.1688e-04, 0.0, 0.0),
    15: (-3.0083, -1.6101e-01, 2.4602e-01, -2.1299e-01, 1.2125e-01, -4.071e-02, 7.3291e-03, -5.5269e-04, 0.0, 0.0),
    16: (0.33293, -7.0267e-02, 9.7102e-02, -6.2434e-02, 2.4087e-02, -3.9697e-03, 8.233e-05, 2.6684e-05, 0.0, 0.0),
    17: (-4.0311, 6.7284e-02, -8.1389e-02, 3.4291e-02, -1.1688e-02, 3.116e-03, -4.8557e-04, 6.3351e-06, 8.2931e-06, -7.1273e-07),
    18: (-1.0296, 1.1337e-01, -1.299e-01, 5.7212e-02, -1.5173e-02, 2.5e-03, -2.442e-04, 1.2638e-05, -3.3268e-07, 9.326e-09),
    19: (-4.6924, -2.277e-01, 1.0965e-01, -3.9766e-02, 1.0855e-02, -1.8976e-03, 1.8923e-04, -8.9594e-06, 6.1674e-08, 6.3391e-09),
    20: (-3.3977, -1.6317e-01, 9.0748e-02, -3.9504e-02, 1.2314e-02, -2.6493e-03, 3.8174e-04, -3.4766e-05, 1.7914e-06, -3.9542e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-1")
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
