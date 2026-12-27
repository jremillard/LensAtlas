"""US12306465B2/embodiment-7: miniature camera lens, 5 elements, 6.26 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.26 / 1.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (5.301, 2.3, (1.544, 56)),
    (-9.3053, 0.667, None),
    (-5.6068, 1.0, (1.686, 18.4)),
    (4.8222, 0.304, None),  # 5
    (3.5862, 2.018, (1.614, 26)),
    (-5.6318, 0.12, None),
    (4.3968, 1.0, (1.66, 20.4)),
    (-16.7045, 0.176, None),
    (-6.9429, 0.5, (1.669, 19.5)),  # 10
    (3.8485, 1.668, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.283, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.161374, -2.18564e-03, 1.9254e-04, -2.16876e-04, 3.77802e-05, -3.52234e-06, -9.87414e-09, 0.0),
    3: (-23.7685, -2.25021e-03, -1.2611e-03, 5.84861e-05, 5.44534e-06, -6.40235e-07, 0.0, 0.0),
    4: (0.845288, 2.22072e-03, -1.69965e-03, 2.3423e-04, -2.85784e-06, -1.72473e-07, 0.0, 0.0),
    5: (-10.0089, -6.46422e-03, -3.39688e-04, 1.77887e-05, 1.83601e-06, 1.31664e-07, -8.87949e-09, 0.0),
    6: (-1.34954, -7.44145e-03, 7.04829e-04, -1.04192e-04, -3.19019e-06, 4.50742e-07, 1.47948e-08, 0.0),
    7: (0.303018, 4.06662e-03, -5.30715e-05, -2.17525e-05, 6.91647e-07, 2.34415e-08, 6.97852e-09, 4.8326e-09),
    8: (-12.2416, 8.53814e-03, -2.72643e-03, -1.38094e-05, 1.52897e-05, 1.26152e-06, -1.16087e-07, 0.0),
    9: (7.30657, 4.9088e-04, -8.48201e-05, -5.23069e-05, 2.57468e-06, 7.68682e-07, -3.80773e-08, -6.89073e-10),
    10: (4.16272, 4.50115e-03, 6.64432e-04, 5.04082e-05, -2.59199e-06, -5.23748e-07, -1.79023e-08, 0.0),
    11: (-6.62515, 6.03839e-03, -1.39423e-03, 1.11477e-04, 7.17519e-06, -1.92828e-06, 7.98211e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12306465B2/embodiment-7")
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
