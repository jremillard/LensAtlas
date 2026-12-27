"""US10288845B2/embodiment-1: camera lens, 5 elements, 12.03 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 12.03 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.145, 2.553, (1.545, 56)),  # 1
    (-13.409, 0.134, None),
    (INF, 0.05, None),  # 3: stop
    (-5.393, 0.448, (1.639, 23.3)),
    (12.808, 0.147, None),  # 5
    (5.082, 0.454, (1.559, 40.4)),
    (4.864, 0.56, None),
    (88.327, 0.372, (1.544, 56)),
    (4.195, 0.47, None),
    (2.982, 0.59, (1.66, 20.4)),  # 10
    (5.262, 0.54, None),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.173, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.22868, -2.3687e-03, 1.2639e-03, -7.8415e-04, 2.305e-04, -4.1059e-05, 3.2818e-06, -7.5225e-08),
    2: (22.567, -4.8794e-02, 1.0426e-01, -8.4589e-02, 3.5185e-02, -8.1172e-03, 9.962e-04, -5.0888e-05),
    4: (-43.815, -2.3554e-02, 1.1208e-01, -8.5019e-02, 2.3751e-02, -2.0131e-04, -1.0584e-03, 1.4247e-04),
    5: (33.851, 1.4902e-01, -3.8572e-01, 7.592e-01, -7.6405e-01, 4.0631e-01, -1.0981e-01, 1.1993e-02),
    6: (8.9544, 8.3662e-02, -4.3855e-01, 9.5576e-01, -1.0255e+00, 5.7964e-01, -1.6583e-01, 1.8996e-02),
    7: (10.482, -5.599e-02, 6.1596e-02, 1.6461e-01, -3.9802e-01, 3.2123e-01, -1.1418e-01, 1.4904e-02),
    8: (29.228, -2.5096e-01, 7.1623e-01, -9.6343e-01, 6.8611e-01, -2.6654e-01, 5.1208e-02, -3.7311e-03),
    9: (-99.179, -1.8969e-01, 6.3994e-01, -9.6064e-01, 7.9393e-01, -3.76e-01, 9.4939e-02, -9.8979e-03),
    10: (-16.759, -6.6425e-02, 1.8163e-01, -2.4073e-01, 1.8265e-01, -7.8697e-02, 1.7844e-02, -1.6516e-03),
    11: (-1.718, -6.6757e-02, 1.0093e-01, -1.2331e-01, 9.3326e-02, -4.0402e-02, 9.1874e-03, -8.5075e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-1")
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
