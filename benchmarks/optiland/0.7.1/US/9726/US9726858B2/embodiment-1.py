"""US9726858B2/embodiment-1: miniature camera lens, 6 elements, 6.6 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.6 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.616, None),  # 1: stop
    (1.401, 0.885, (1.544, 55.9)),
    (-7.705, 0.074, None),
    (19.967, 0.24, (1.64, 23.3)),
    (2.042, 0.454, None),  # 5
    (55.581, 0.24, (1.53, 55.8)),
    (4.126, 1.345, None),
    (-1.523, 0.27, (1.53, 55.8)),
    (-1.444, 0.264, None),
    (-7.396, 0.581, (1.65, 21.4)),  # 10
    (-4.895, 0.131, None),
    (-1.157, 0.2, (1.535, 55.7)),
    (-7.189, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.254, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.14062, 1.2898e-02, -1.1888e-02, 4.3094e-02, -5.0838e-02, 2.2376e-02, 0.0),
    3: (-24.597, -1.2643e-03, 1.0847e-01, -1.9256e-01, 1.9036e-01, -6.9492e-02, 0.0),
    4: (-90.0, -1.1763e-01, 3.2621e-01, -3.4642e-01, 3.2732e-01, -1.6521e-01, 0.0),
    5: (1.4728, -1.1112e-01, 4.682e-01, -5.0545e-01, 1.0867e+00, -6.4991e-01, 0.0),
    6: (90.0, 1.0369e-01, 1.3229e-01, 2.0065e-02, 2.5143e-02, -1.0907e-01, 0.0),
    7: (16.51, 1.1413e-01, 1.5192e-01, -3.0298e-01, 4.6286e-01, -3.7086e-01, 0.0),
    8: (-25.852, -6.8541e-02, 2.1741e-02, 2.7936e-03, -8.0163e-04, -1.2918e-03, 0.0),
    9: (-67.595, 3.32e-02, 8.9354e-03, 2.4797e-03, -1.1932e-03, -3.5593e-04, -2.9943e-04),
    10: (19.876, 4.6773e-02, -1.0866e-01, 8.4133e-02, -2.978e-02, 5.5338e-03, 0.0),
    11: (-3.0145, 1.3718e-02, -1.252e-01, 9.5116e-02, -3.5972e-02, 5.7571e-03, 1.8593e-05),
    12: (-52.456, -3.3785e-01, 3.468e-01, -1.7013e-01, 4.1184e-02, -3.8257e-03, -4.387e-07),
    13: (0.62812, -2.4058e-01, 2.6195e-01, -1.3165e-01, 3.6076e-02, -5.3941e-03, 3.3997e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-1")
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
