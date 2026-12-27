"""US10330891B2/embodiment-4: wide-angle lens, 6 elements, 2.54 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.54 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.571, 0.443, (1.544, 55.9)),  # 1
    (3.684, 0.072, None),
    (INF, 0.105, None),  # 3: stop
    (-7.093, 0.396, (1.544, 55.9)),
    (-2.153, 0.031, None),  # 5
    (-64.832, 0.25, (1.66, 20.4)),
    (4.833, 0.113, None),
    (6.152, 0.28, (1.544, 55.9)),
    (3.944, 0.146, None),
    (-2.777, 0.88, (1.544, 55.9)),  # 10
    (-0.616, 0.045, None),
    (1.796, 0.39, (1.576, 36.4)),
    (0.53, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.226, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.38806, 3.1918e-03, -3.477e-02, 9.3345e-02, -1.6165e-01, 0.0, 0.0, 0.0),
    2: (-20.686, 3.872e-02, 1.5007e-02, -5.1553e-01, 4.4129e-01, 0.0, 0.0, 0.0),
    4: (-11.894, -7.3617e-02, -1.4305e-01, -1.4626e-01, -2.0944e-01, 0.0, 0.0, 0.0),
    5: (-3.8728, -5.6101e-01, 1.6339e+00, -4.9427e+00, 6.8277e+00, -4.0008e+00, 0.0, 0.0),
    6: (-90.0, -6.0897e-01, 1.538e+00, -4.925e+00, 6.9683e+00, -4.8707e+00, 0.0, 0.0),
    7: (-69.165, -2.2355e-01, 1.9106e-01, -3.2132e-01, 5.2298e-02, 1.8367e-01, -7.1001e-02, 0.0),
    8: (-38.939, -4.1874e-01, 1.3896e-01, -2.8309e-01, 5.5587e-01, -2.3905e-01, 1.026e-02, 0.0),
    9: (-24.429, -2.3101e-01, 1.3286e-01, -2.192e-01, 1.2656e-01, -8.3785e-02, 4.9684e-02, 0.0),
    10: (-0.053677, -6.5951e-03, 2.4241e-02, 1.5483e-01, -6.2336e-01, 6.3957e-01, -2.3663e-01, 2.4819e-02),
    11: (-1.6632, 3.2129e-01, -9.7452e-01, 1.3826e+00, -1.2815e+00, 7.4642e-01, -2.2554e-01, 2.6122e-02),
    12: (-69.037, 3.4875e-02, -2.3076e-01, 1.9065e-01, -7.6828e-02, 1.1276e-02, 1.116e-03, -3.3069e-04),
    13: (-4.8536, -6.0023e-02, -2.2081e-03, 1.2101e-02, -5.7736e-03, 1.2473e-03, -1.3333e-04, 5.7747e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330891B2/embodiment-4")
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
