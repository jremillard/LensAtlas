"""US10215955B2/embodiment-7: wide-angle lens, 5 elements, 3.57 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.57 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.482, 0.466, (1.544, 56)),  # 1
    (6.069, 0.12, None),
    (INF, 0.211, None),  # 3: stop
    (-6.011, 0.517, (1.514, 56.8)),
    (-1.822, 0.04, None),  # 5
    (-100.0, 0.457, (1.66, 20.4)),
    (6.233, 0.563, None),
    (-1.884, 1.228, (1.544, 56)),
    (-1.025, 0.045, None),
    (3.582, 0.931, (1.639, 23.5)),  # 10
    (1.147, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.9704, 6.1591e-03, -1.312e-02, -3.6253e-03, -2.6792e-02, 1.1137e-02, 0.0, 0.0),
    2: (-70.124, 4.8147e-03, -5.7585e-02, -3.2759e-02, 2.4504e-02, 6.5841e-03, 0.0, 0.0),
    4: (-18.737, -5.0512e-02, 3.2492e-02, -3.9496e-01, 9.5664e-01, -1.3244e+00, 7.4507e-01, 0.0),
    5: (-0.45431, -5.1638e-02, -3.1415e-02, 1.4226e-01, -2.9508e-01, 1.5176e-01, 0.0, 0.0),
    6: (-90.0, -1.5234e-01, 5.1472e-02, -7.9267e-02, 4.8961e-02, -5.8112e-02, 1.7585e-02, 0.0),
    7: (-27.254, -8.1687e-02, 1.0983e-02, 8.6757e-04, -4.9529e-03, 1.6482e-03, 0.0, 0.0),
    8: (-0.14992, 9.3388e-03, 2.6294e-02, -8.2433e-02, 8.1864e-02, -3.3892e-02, 6.8015e-03, -5.6587e-04),
    9: (-1.4367, 4.8028e-02, -8.5821e-02, 5.9596e-02, -2.8535e-02, 7.4965e-03, -7.2721e-04, 0.0),
    10: (-0.42051, -5.58e-02, 6.9414e-03, -1.7818e-03, 6.7741e-04, -1.4667e-04, 1.1137e-05, 0.0),
    11: (-4.8612, -2.3923e-02, 3.5015e-03, -4.2243e-04, 4.6542e-05, -5.2106e-06, 3.3392e-07, -7.6775e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215955B2/embodiment-7")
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
