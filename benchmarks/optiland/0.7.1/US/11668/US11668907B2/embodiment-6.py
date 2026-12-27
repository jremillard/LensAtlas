"""US11668907B2/embodiment-6: miniature camera lens, 6 elements, 7.24 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.24 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.918, 1.324, (1.544, 56)),  # 1
    (-31.96, 0.003, None),
    (INF, 0.059, None),  # 3: stop
    (6.35, 0.402, (1.669, 19.5)),
    (3.412, 0.352, None),  # 5
    (16.427, 0.277, (1.534, 55.9)),
    (4.616, 0.23, None),
    (INF, 0.464, None),
    (-4.314, 0.215, (1.562, 44.6)),
    (38.847, 1.25, None),  # 10
    (-5.2, 0.636, (1.679, 18.4)),
    (-1.917, 0.059, None),
    (-1.685, 0.3, (1.544, 56)),
    (75.672, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.107, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.39764, 5.7476e-03, -5.5404e-03, -3.7891e-03, 1.9318e-02, -1.6916e-02, 6.0686e-03, -7.7132e-04, 0.0, 0.0),
    2: (90.0, -3.8445e-01, 1.1032e+00, -1.4951e+00, 1.1612e+00, -5.2703e-01, 1.334e-01, -1.4999e-02, 0.0, 0.0),
    4: (-61.242, -3.9839e-01, 1.2179e+00, -1.5863e+00, 9.9635e-01, -2.0965e-01, -5.3032e-02, 2.1928e-02, 0.0, 0.0),
    5: (-3.6027, -2.6383e-02, 3.3116e-01, -2.4396e-01, -3.1822e-01, 6.0044e-01, -2.4256e-01, 6.3158e-09, 0.0, 0.0),
    6: (90.0, 2.7194e-01, -3.5497e-01, 8.2792e-01, -1.655e+00, 1.9804e+00, -1.2288e+00, 3.1422e-01, 0.0, 0.0),
    7: (25.886, 1.024e-01, 1.4785e-02, -2.2154e+00, 8.8357e+00, -1.8011e+01, 1.8371e+01, -7.5664e+00, 0.0, 0.0),
    9: (5.5413, -1.7042e-01, -8.7772e-01, 3.8303e+00, -6.7991e+00, -6.8097e+00, 4.557e+01, -6.5915e+01, 3.2319e+01, 0.0),
    10: (-43.16, -9.6224e-02, -5.2813e-01, 2.9978e+00, -8.1734e+00, 1.29e+01, -1.1238e+01, 4.5107e+00, -1.8586e-01, -2.4086e-01),
    11: (1.3345, -1.0433e-01, 3.7998e-01, -7.9357e-01, 9.5954e-01, -6.9543e-01, 3.1032e-01, -8.3782e-02, 1.2572e-02, -8.0536e-04),
    12: (-0.16294, -5.4944e-03, 8.5979e-02, -1.2721e-01, 9.8143e-02, -3.8881e-02, 7.7906e-03, -6.2346e-04, 0.0, 0.0),
    13: (-0.4531, 5.2332e-02, -3.5111e-01, 8.5547e-01, -9.6885e-01, 6.2785e-01, -2.4573e-01, 5.7586e-02, -7.4515e-03, 4.097e-04),
    14: (-90.0, -2.9258e-01, 1.791e-01, 7.384e-02, -1.8456e-01, 1.2825e-01, -4.7664e-02, 1.0194e-02, -1.185e-03, 5.8138e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-6")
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
