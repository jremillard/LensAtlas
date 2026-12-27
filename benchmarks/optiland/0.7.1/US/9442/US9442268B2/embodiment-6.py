"""US9442268B2/embodiment-6: miniature camera lens, 4 elements, 1.81 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.81 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.124, None),  # 1: stop
    (0.769, 0.419, (1.544, 55.9)),
    (3.518, 0.107, None),
    (-79.504, 0.2, (1.64, 23.3)),
    (2.325, 0.155, None),  # 5
    (-2.974, 0.406, (1.544, 55.9)),
    (-0.416, 0.045, None),
    (42.505, 0.206, (1.544, 55.9)),
    (0.45, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.68076, 1.9352e-01, -2.1566e-01, 3.8076e+00, -1.3505e+01, 0.0, 0.0, 0.0),
    3: (-66.511, -2.3536e-01, -3.1579e+00, 5.5043e+00, -1.7744e+01, 0.0, 0.0, 0.0),
    4: (1.0, -1.166e+00, -4.1824e+00, 4.5404e+00, 7.2926e+01, -1.7017e+02, 0.0, 0.0),
    5: (18.053, -3.6697e-01, -2.6543e+00, 7.3984e+00, 0.0, 0.0, 0.0, 0.0),
    6: (28.829, 6.8299e-01, -3.4056e+00, 5.4196e+01, -4.0908e+02, 1.5752e+03, -3.1587e+03, 2.4643e+03),
    7: (-4.064, -6.7244e-01, 1.0879e+00, 1.7908e+01, -4.2233e+01, -3.0832e+01, 1.6119e+02, -1.2194e+02),
    8: (-90.0, -1.9155e+00, 7.8225e+00, -1.805e+01, 2.7918e+01, -2.7604e+01, 1.5482e+01, -3.7215e+00),
    9: (-7.5531, -1.2374e+00, 3.7692e+00, -8.5627e+00, 1.2803e+01, -1.2114e+01, 6.476e+00, -1.4598e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9442268B2/embodiment-6")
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
