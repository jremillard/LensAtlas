"""US10656386B2/embodiment-7: wide-angle lens, 6 elements, 3.04 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.061, None),  # 1: stop
    (2.278, 0.344, (1.545, 56.1)),
    (5.245, 0.1, None),
    (101.904, 0.544, (1.545, 56.1)),
    (-2.115, 0.03, None),  # 5
    (3.211, 0.24, (1.614, 25.6)),
    (1.756, 0.364, None),
    (-1.639, 0.28, (1.584, 28.2)),
    (22.828, 0.052, None),
    (2.37, 0.927, (1.545, 56.1)),  # 10
    (-0.605, 0.034, None),
    (13.828, 0.356, (1.545, 56.1)),
    (0.574, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (7.2241, -1.1706e-01, -3.6991e-01, 3.3429e-01, -5.2375e-01, -6.1512e-01, 1.9983e-01, 0.0),
    3: (20.999, -2.4989e-02, -3.9752e-01, -5.4505e-01, 3.841e-01, 6.3356e-01, -2.3966e-01, 0.0),
    4: (90.0, 1.4018e-01, -3.9273e-01, 4.6233e-01, -3.0545e+00, 4.5854e+00, -7.9922e-02, -1.9321e+00),
    5: (-1.2504, 6.4091e-02, -2.9874e-01, -7.5879e-02, 9.416e-01, -2.2802e+00, 2.4238e+00, -9.3649e-01),
    6: (-90.0, 8.8693e-02, -1.4561e+00, 3.0922e+00, -4.8163e+00, 4.0679e+00, -1.5636e+00, 2.3882e-01),
    7: (-9.4138, 4.6931e-02, -4.8437e-01, 9.2595e-01, -1.05e+00, 7.3587e-01, -2.9834e-01, 5.2793e-02),
    8: (-9.7767, 8.3471e-02, -5.6388e-01, 1.1589e+00, -9.2372e-01, 2.1883e-01, 8.1311e-02, -3.7093e-02),
    9: (83.862, -2.9456e-01, 7.1601e-01, -1.548e+00, 1.8914e+00, -1.3608e+00, 5.4084e-01, -8.8844e-02),
    10: (-89.995, -1.1263e-01, 3.0204e-01, -3.9259e-01, 2.9758e-01, -1.3386e-01, 3.2821e-02, -3.4169e-03),
    11: (-3.8521, -1.1134e-01, 4.1855e-02, 1.1898e-01, -1.0257e-01, 3.481e-02, -5.588e-03, 3.5139e-04),
    12: (-6.8727, -4.7838e-02, -3.2319e-02, 1.3238e-02, -1.5986e-04, -2.866e-04, -5.4332e-07, 3.462e-06),
    13: (-5.2264, -5.367e-02, 5.2634e-03, 2.6646e-03, -1.4834e-03, 3.2522e-04, -3.5011e-05, 1.4946e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656386B2/embodiment-7")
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
