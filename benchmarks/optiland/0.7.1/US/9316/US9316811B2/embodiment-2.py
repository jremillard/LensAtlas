"""US9316811B2/embodiment-2: miniature camera lens, 6 elements, 3.14 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.14 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.132, None),  # 1: stop
    (1.468, 0.592, (1.544, 55.9)),
    (-6.064, 0.059, None),
    (-2.501, 0.23, (1.634, 23.8)),
    (-12.233, 0.377, None),  # 5
    (9.276, 0.252, (1.634, 23.8)),
    (12.456, 0.231, None),
    (-2.153, 0.863, (1.544, 55.9)),
    (-0.682, 0.161, None),
    (-8.598, 0.244, (1.555, 36.3)),  # 10
    (0.951, 0.091, None),
    (2.583, 0.25, (1.614, 25.6)),
    (1.884, 0.36, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.234, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.3989, 1.5669e-01, -3.0009e-02, -3.064e-01, 8.1572e-01, -1.0658e+00, 6.237e-01, -2.4369e-01),
    3: (-90.0, 1.8082e-02, 5.1895e-02, -8.6886e-01, 2.2042e+00, -3.0319e+00, 1.8568e+00, -3.4851e-01),
    4: (-42.438, -7.6133e-02, 5.7183e-01, -2.1055e+00, 4.2257e+00, -4.9317e+00, 2.9184e+00, -6.2459e-01),
    5: (-1.0, 1.3488e-01, -4.376e-01, 1.1243e+00, -2.3828e+00, 2.891e+00, -1.8882e+00, 4.2267e-01),
    6: (-59.841, -1.7552e-01, -8.8493e-01, 3.0501e+00, -7.5988e+00, 1.0247e+01, -7.0617e+00, 1.8139e+00),
    7: (53.96, -9.2805e-02, -3.0122e-01, 7.6383e-01, -1.1459e+00, 1.1573e+00, -5.7211e-01, 1.0572e-01),
    8: (-0.79894, 8.1209e-03, 1.5484e-02, 5.9591e-03, 2.6931e-03, 3.7597e-04, 6.9673e-04, 9.427e-04),
    9: (-4.2519, -4.1283e-01, 7.8749e-01, -1.2411e+00, 1.2479e+00, -7.6647e-01, 2.6252e-01, -3.7591e-02),
    10: (-59.525, -2.9036e-01, 4.674e-01, -5.6216e-01, 3.9392e-01, -1.513e-01, 2.96e-02, -2.3067e-03),
    11: (-11.081, -3.6603e-01, 5.3583e-01, -3.9322e-01, 1.5937e-01, -3.6639e-02, 4.407e-03, -2.1298e-04),
    12: (0.0077366, -1.9987e-01, 1.7819e-01, -7.7028e-02, 8.4384e-03, 2.3977e-03, -6.5069e-04, 4.2224e-05),
    13: (-0.36443, -1.0062e-01, -2.4222e-02, 4.9863e-02, -2.8291e-02, 7.2607e-03, -8.5348e-04, 3.625e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316811B2/embodiment-2")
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
