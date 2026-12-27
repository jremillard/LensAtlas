"""US9335514B2/embodiment-9: miniature camera lens, 5 elements, 1.43 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.43 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.694, 0.533, (1.633, 23.4)),  # 1
    (64.803, 0.346, None),
    (INF, 0.012, None),  # 3: stop
    (-12.296, 0.366, (1.544, 55.9)),
    (-1.029, 0.048, None),  # 5
    (-2.841, 0.23, (1.633, 23.4)),
    (3.382, 0.045, None),
    (-3.12, 0.569, (1.544, 55.9)),
    (-0.566, 0.146, None),
    (0.791, 0.28, (1.535, 55.7)),  # 10
    (0.416, 0.375, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.145, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 2.1338e-01, -2.2191e-02, -1.7331e-01, 5.8305e-01, -6.9807e-01, 3.8828e-01, -5.7847e-02),
    2: (-90.0, 3.7895e-01, 2.6806e+00, -3.2104e+01, 1.9125e+02, -6.0991e+02, 1.0086e+03, -6.6967e+02),
    4: (72.071, -1.3414e-01, 1.4257e+00, 1.9769e+01, -3.3005e+03, 6.6783e+04, -5.6992e+05, 1.7726e+06),
    5: (-3.5963, -2.9036e+00, 1.1641e+01, -8.7012e+01, 6.9259e+02, -6.3783e+03, 3.0845e+04, -5.4156e+04),
    6: (37.895, -3.8744e+00, 1.1077e+01, -4.419e+01, 1.9954e+02, -2.2712e+03, 1.1732e+04, -9.8157e+03),
    7: (-29.174, -6.4588e-01, -2.6943e+00, 5.8189e+00, -2.7108e+00, -2.4686e+00, 5.6402e+00, 4.8087e+01),
    8: (9.7312, 1.4797e+00, -7.897e+00, 1.0125e+01, 4.9749e+01, -1.8715e+02, 2.4826e+02, -1.2208e+02),
    9: (-4.504, -2.4115e+00, 1.1793e+01, -4.2653e+01, 9.4638e+01, -9.8679e+01, 3.6508e+01, 2.6815e+00),
    10: (-10.451, -7.7383e-01, 7.1059e-01, -2.2067e+00, 6.3882e+00, -9.0855e+00, 6.6873e+00, -2.0385e+00),
    11: (-3.4181, -7.2597e-01, 1.2643e+00, -2.3593e+00, 3.299e+00, -2.8876e+00, 1.3791e+00, -2.7242e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335514B2/embodiment-9")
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
