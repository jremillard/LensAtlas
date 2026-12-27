"""US10571661B2/embodiment-10: miniature camera lens, 8 elements, 4.06 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.06 / 1.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.959, 0.297, (1.545, 56)),  # 1
    (2.798, 0.039, None),
    (3.026, 0.506, (1.545, 56)),
    (10.258, -0.002, None),
    (INF, 0.111, None),  # 5: stop
    (-1041.667, 0.23, (1.671, 19.5)),
    (5.881, 0.129, None),
    (3.602, 0.451, (1.544, 56)),
    (-46.484, 0.013, None),
    (INF, 0.371, None),  # 10
    (-12.365, 0.3, (1.66, 20.4)),
    (11.485, 0.071, None),
    (-4.23, 0.358, (1.544, 56)),
    (-1.614, 0.025, None),
    (4.798, 0.3, (1.671, 19.5)),  # 15
    (4.59, 0.578, None),
    (4.266, 0.3, (1.544, 56)),
    (1.32, 0.4, None),
    (INF, 0.21, (1.544, 56)),
    (INF, 0.393, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.60556, -8.3741e-03, -1.6417e-02, 8.4071e-03, -1.0182e-02, 2.5311e-03, 6.9747e-05, 0.0, 0.0, 0.0),
    2: (-0.84455, -2.6501e-02, -4.6885e-02, 1.1271e-01, -7.5986e-02, 1.5785e-02, 0.0, 0.0, 0.0, 0.0),
    3: (2.1571, -2.8003e-02, -2.3213e-02, 8.2872e-02, -4.8074e-02, 5.9742e-03, 0.0, 0.0, 0.0, 0.0),
    4: (59.39, -2.6517e-02, -3.1824e-02, -4.5687e-03, 2.318e-02, -9.8772e-03, 0.0, 0.0, 0.0, 0.0),
    6: (90.0, -2.4209e-02, -4.5232e-02, 8.198e-02, -5.1736e-02, 2.1854e-02, -4.0277e-03, 0.0, 0.0, 0.0),
    7: (-32.646, -4.2746e-02, 2.6258e-02, -5.5389e-02, 1.4472e-01, -1.309e-01, 4.6522e-02, 0.0, 0.0, 0.0),
    8: (-16.787, -2.0063e-02, -4.6782e-02, 3.2844e-02, -3.8924e-02, 2.5612e-02, -3.0798e-03, 0.0, 0.0, 0.0),
    9: (90.0, -1.7117e-02, -9.7268e-02, 1.293e-01, -1.6023e-01, 9.9797e-02, -2.4716e-02, 0.0, 0.0, 0.0),
    11: (42.796, -1.8856e-01, 8.1209e-02, -9.9971e-02, -1.1909e-02, 1.5529e-01, -1.4019e-01, 4.0116e-02, 0.0, 0.0),
    12: (-21.561, -3.6612e-01, 9.3632e-01, -2.027e+00, 2.2815e+00, -1.3704e+00, 4.133e-01, -4.8441e-02, 0.0, 0.0),
    13: (9.227, -2.6363e-01, 1.4858e+00, -3.2684e+00, 3.729e+00, -2.3479e+00, 7.7303e-01, -1.0435e-01, 0.0, 0.0),
    14: (-1.1971, 2.1795e-01, -3.5621e-01, 4.2151e-01, -3.2367e-01, 1.4055e-01, -3.0273e-02, 2.4202e-03, 0.0, 0.0),
    15: (-2.1723, 2.3237e-01, -6.188e-01, 7.2908e-01, -5.941e-01, 3.2192e-01, -1.133e-01, 2.3351e-02, -2.0978e-03, 0.0),
    16: (-14.325, 9.1735e-02, -1.9923e-01, 1.4721e-01, -7.0472e-02, 2.0536e-02, -3.1933e-03, 2.0136e-04, 0.0, 0.0),
    17: (-6.8662, -4.586e-01, 3.0887e-01, -2.0552e-01, 1.228e-01, -4.9033e-02, 1.2089e-02, -1.7803e-03, 1.4424e-04, -4.9635e-06),
    18: (-7.1427, -2.092e-01, 1.1355e-01, -3.8589e-02, 2.5904e-03, 4.0231e-03, -1.9055e-03, 4.027e-04, -4.2922e-05, 1.8691e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-10")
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
