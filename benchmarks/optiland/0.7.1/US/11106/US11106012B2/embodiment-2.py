"""US11106012B2/embodiment-2: wide-angle lens, 6 elements, 2.64 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.64 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.058, 0.373, (1.61, 25.3)),  # 1
    (-3.392, 0.042, None),
    (1.312, 0.389, (1.645, 20.3)),
    (1.096, 0.342, None),
    (INF, 0.12, None),  # 5: stop
    (3.959, 0.627, (1.544, 56)),
    (-2.119, -0.151, None),
    (INF, 0.4, None),
    (-5.116, 0.28, (1.615, 22.1)),
    (7.159, 0.206, None),  # 10
    (-6.325, 0.811, (1.544, 56)),
    (-0.698, 0.132, None),
    (2.709, 0.34, (1.544, 56)),
    (0.637, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.488, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-49.341, 1.1706e-01, -6.5882e-02, 2.7725e-02, 6.3868e-03, -1.4431e-02, 8.037e-03, -2.2377e-03, 3.0782e-04, -1.6097e-05),
    2: (-90.0, 1.4912e-01, -2.0554e-01, 3.5319e-01, -4.3091e-01, 3.6695e-01, -2.0783e-01, 7.336e-02, -1.4533e-02, 1.23e-03),
    3: (-0.86623, 2.2735e-02, -6.3521e-01, 2.4331e+00, -6.0699e+00, 1.0421e+01, -1.1774e+01, 8.1587e+00, -3.0714e+00, 4.6769e-01),
    4: (-1.1925, -2.378e-01, 2.2941e+00, -1.9606e+01, 1.2425e+02, -5.1893e+02, 1.404e+03, -2.358e+03, 2.2309e+03, -9.0497e+02),
    6: (-9.9626, -9.8256e-03, -1.1355e-02, -3.849e-01, 3.0293e+00, -1.5375e+01, 4.538e+01, -7.7e+01, 6.9139e+01, -2.4879e+01),
    7: (0.26798, -1.9674e-01, -5.7741e-01, 4.638e+00, -2.127e+01, 6.2562e+01, -1.181e+02, 1.3792e+02, -9.1068e+01, 2.6093e+01),
    9: (-8.7157, -7.0675e-01, 1.4926e+00, -7.294e+00, 2.5288e+01, -5.0145e+01, 6.088e+01, -4.5589e+01, 1.9545e+01, -3.6873e+00),
    10: (26.567, -4.7555e-01, 9.6873e-01, -2.9806e+00, 6.577e+00, -8.6402e+00, 6.9252e+00, -3.3643e+00, 9.1675e-01, -1.0801e-01),
    11: (1.7161, -5.9606e-02, 4.8836e-01, -1.7015e+00, 3.0839e+00, -3.2404e+00, 2.0828e+00, -8.1322e-01, 1.7773e-01, -1.6711e-02),
    12: (-4.4032, -3.4264e-01, 6.0112e-01, -7.5525e-01, 6.7077e-01, -3.7543e-01, 1.354e-01, -3.2547e-02, 4.972e-03, -3.6681e-04),
    13: (-2.243, -2.2804e-01, 8.9888e-02, 1.2414e-02, -3.4419e-02, 1.7469e-02, -4.3378e-03, 5.6481e-04, -3.4835e-05, 6.6937e-07),
    14: (-4.3976, -1.383e-01, 8.3073e-02, -3.5614e-02, 1.0085e-02, -1.9323e-03, 2.4723e-04, -1.9341e-05, 7.3936e-07, -6.1729e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106012B2/embodiment-2")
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
