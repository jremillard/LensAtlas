"""US10606035B2/embodiment-4: miniature camera lens, 7 elements, 3.95 mm, f/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.95 / 1.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.447, None),  # 1: stop
    (1.804, 0.682, (1.545, 56)),
    (3.977, 0.112, None),
    (2.783, 0.23, (1.669, 19.5)),
    (2.105, 0.209, None),  # 5
    (INF, -0.009, None),
    (3.083, 0.426, (1.544, 56)),
    (10.621, -0.113, None),
    (INF, 0.359, None),
    (-64.351, 0.299, (1.669, 19.5)),  # 10
    (9.797, 0.112, None),
    (-4.045, 0.444, (1.566, 37.4)),
    (-1.551, 0.05, None),
    (5.019, 0.355, (1.669, 19.5)),
    (3.842, 0.409, None),  # 15
    (2.962, 0.36, (1.566, 37.4)),
    (1.292, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36818, -1.9662e-03, 2.0708e-02, -3.5051e-02, 2.867e-02, -1.2548e-02, 8.7461e-04, 0.0, 0.0, 0.0),
    3: (-3.857, -1.3385e-01, 1.4436e-01, -1.2712e-01, 5.7411e-02, -1.1526e-02, -3.8881e-05, 0.0, 0.0, 0.0),
    4: (-37.508, -9.1973e-02, -2.7913e-02, 2.6757e-01, -3.5815e-01, 2.2179e-01, -5.1797e-02, 0.0, 0.0, 0.0),
    5: (-19.429, -3.9305e-03, -7.6238e-02, 1.6477e-01, -6.7234e-02, -6.346e-02, 5.5806e-02, 0.0, 0.0, 0.0),
    7: (-29.332, 3.5559e-02, -1.0295e-01, -1.9121e-02, 1.3003e-01, -1.8002e-01, 8.5098e-02, 0.0, 0.0, 0.0),
    8: (-8.1557, -6.3602e-02, -4.0777e-02, -2.4391e-02, 9.1403e-03, 3.1218e-03, 0.0, 0.0, 0.0, 0.0),
    10: (38.601, -2.2413e-01, 4.396e-02, -9.0078e-02, -4.0909e-02, 4.1421e-01, -4.3064e-01, 1.3217e-01, 0.0, 0.0),
    11: (-17.194, -3.6789e-01, 9.8444e-01, -2.3448e+00, 2.8866e+00, -1.8532e+00, 5.8466e-01, -7.0402e-02, 0.0, 0.0),
    12: (8.3674, -2.4503e-01, 1.4528e+00, -3.2608e+00, 3.759e+00, -2.3786e+00, 7.8649e-01, -1.061e-01, 0.0, 0.0),
    13: (-1.143, 2.1539e-01, -5.515e-01, 9.6831e-01, -1.0182e+00, 6.0104e-01, -1.812e-01, 2.1713e-02, 0.0, 0.0),
    14: (5.4988, 3.4843e-01, -1.1582e+00, 1.8174e+00, -1.9256e+00, 1.3478e+00, -6.0271e-01, 1.591e-01, -2.1217e-02, 9.6741e-04),
    15: (-1.6812, 1.654e-01, -4.8687e-01, 5.5046e-01, -4.1065e-01, 2.0844e-01, -7.0879e-02, 1.5378e-02, -1.9087e-03, 1.0237e-04),
    16: (-25.544, -3.3492e-01, 2.3132e-01, -2.1536e-01, 1.7357e-01, -8.3338e-02, 2.3544e-02, -3.8972e-03, 3.5143e-04, -1.3363e-05),
    17: (-6.4772, -2.3152e-01, 1.6817e-01, -1.1175e-01, 5.7153e-02, -1.9928e-02, 4.5208e-03, -6.3681e-04, 5.0388e-05, -1.7038e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-4")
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
