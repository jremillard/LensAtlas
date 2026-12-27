"""US11686922B2/embodiment-4: wide-angle lens, 7 elements, 3.87 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.87 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.089, 0.51, (1.568, 39.9)),  # 1
    (-29.578, 0.032, None),
    (1.778, 0.355, (1.639, 23.5)),
    (1.912, 0.386, None),
    (INF, 0.049, None),  # 5: stop
    (14.67, 0.961, (1.545, 56)),
    (-2.428, -0.247, None),
    (INF, 0.738, None),
    (-3.314, 0.36, (1.669, 19.5)),
    (-10.032, 0.24, None),  # 10
    (-2.811, 1.054, (1.545, 56)),
    (-0.988, 0.03, None),
    (2.22, 0.5, (1.547, 54.4)),
    (0.96, 0.459, None),
    (46.43, 0.535, (1.643, 22.8)),  # 15
    (6.187, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-89.596, 6.9216e-02, -3.6646e-02, 1.7315e-02, -5.7147e-03, 1.224e-03, -1.5166e-04, 8.1328e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-90.0, 6.4761e-02, -5.0665e-02, 3.0389e-02, -1.2244e-02, 3.0746e-03, -4.3949e-04, 2.766e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.8792, -1.0348e-02, -8.3918e-03, -2.1782e-02, 2.5326e-02, -9.3448e-03, 1.3777e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.551, -4.329e-02, 1.171e-01, -2.8815e-01, 4.4081e-01, -3.4503e-01, 1.2085e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (17.473, -1.0491e-02, -3.065e-02, 3.776e-02, -2.4022e-02, -4.5078e-02, 3.9708e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.7443, -3.5881e-02, -5.0918e-02, 1.3677e-01, -2.1742e-01, 1.9343e-01, -9.3411e-02, 1.8231e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.3862e-01, 1.4543e-03, -5.5716e-02, 1.7277e-01, -1.6159e-01, 7.1248e-02, -1.3858e-02, 7.6334e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.2199e-02, -3.9267e-02, -1.1346e-02, 8.4156e-02, -8.0031e-02, 3.7625e-02, -1.0005e-02, 1.4797e-03, -9.7108e-05, 0.0, 0.0, 0.0),
    11: (-0.8519, 8.8525e-02, -8.1292e-02, -3.3399e-02, 1.123e-01, -8.808e-02, 3.573e-02, -8.2258e-03, 1.0229e-03, -5.3534e-05, 0.0, 0.0, 0.0),
    12: (-4.4007, -1.8834e-01, 1.9018e-01, -1.5855e-01, 8.984e-02, -3.1726e-02, 7.0861e-03, -9.9065e-04, 7.9664e-05, -2.8115e-06, 0.0, 0.0, 0.0),
    13: (-6.5038, -1.1256e-01, 5.5741e-02, -1.8497e-02, 4.4733e-03, -8.0304e-04, 1.0285e-04, -8.8885e-06, 4.8559e-07, -1.5038e-08, 2.0034e-10, 0.0, 0.0),
    14: (-5.0202, -4.531e-02, 2.7017e-02, -1.1511e-02, 3.3112e-03, -6.5156e-04, 8.7813e-05, -8.0704e-06, 4.966e-07, -1.956e-08, 4.4568e-10, -4.4684e-12, 0.0),
    15: (66.486, 7.2079e-02, -4.0288e-02, 1.2987e-02, -2.928e-03, 4.614e-04, -5.0063e-05, 3.6994e-06, -1.827e-07, 5.7833e-09, -1.0721e-10, 9.326e-13, -1.3876e-15),
    16: (-4.7068, 3.5868e-02, -2.7289e-02, 9.5581e-03, -2.167e-03, 3.3276e-04, -3.514e-05, 2.5764e-06, -1.3112e-07, 4.5568e-09, -1.0356e-10, 1.3939e-12, -8.4717e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11686922B2/embodiment-4")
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
