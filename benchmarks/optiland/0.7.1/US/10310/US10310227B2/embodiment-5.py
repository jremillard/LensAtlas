"""US10310227B2/embodiment-5: miniature camera lens, 7 elements, 4.11 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.11 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.58, None),  # 1: stop
    (2.04, 0.71, (1.534, 55.9)),
    (8.647, 0.208, None),
    (3.135, 0.2, (1.671, 19.3)),
    (1.737, 0.066, None),  # 5
    (2.921, 0.524, (1.559, 40.4)),
    (32.258, 0.0, None),
    (INF, 0.274, None),
    (28.236, 0.2, (1.634, 23.8)),
    (17.214, 0.298, None),  # 10
    (-19.846, 0.671, (1.534, 55.9)),
    (-3.227, 0.074, None),
    (8.162, 0.466, (1.534, 55.9)),
    (11.882, 0.634, None),
    (168.979, 0.238, (1.534, 55.9)),  # 15
    (1.583, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.198, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.34676, 3.3401e-03, 4.0881e-04, 1.044e-02, -1.9707e-02, 1.7883e-02, -7.6123e-03, 1.3232e-03, 0.0, 0.0),
    3: (-5.5111, -1.0873e-02, 4.377e-02, -7.7076e-02, 9.1328e-02, -6.2509e-02, 2.3306e-02, -3.6057e-03, 0.0, 0.0),
    4: (-0.4, -1.5294e-01, 2.0546e-01, -3.2025e-01, 3.6043e-01, -2.4853e-01, 9.2065e-02, -1.4278e-02, 0.0, 0.0),
    5: (-0.60517, -1.7869e-01, 3.068e-01, -4.9409e-01, 4.7116e-01, -2.4683e-01, 6.2472e-02, -5.7622e-03, 0.0, 0.0),
    6: (-6.8499, 2.8887e-03, 1.2962e-01, -2.1506e-01, 1.2929e-01, 1.6257e-02, -4.1725e-02, 1.1374e-02, 0.0, 0.0),
    7: (-57.411, -4.0137e-02, 2.6369e-02, -3.0396e-02, 3.7709e-02, -4.7128e-02, 3.6547e-02, -1.0118e-02, 0.0, 0.0),
    9: (-6.0793, -1.7788e-01, -5.0725e-02, 1.941e-01, -2.7272e-01, 2.2408e-01, -9.3723e-02, 1.5845e-02, 0.0, 0.0),
    10: (-0.000071763, -1.5303e-01, -3.2481e-02, 2.875e-02, 1.3676e-01, -2.7587e-01, 2.4746e-01, -1.106e-01, 2.0418e-02, 0.0),
    11: (-46.232, 2.1835e-02, -9.0723e-02, -7.4738e-02, 3.5803e-01, -5.658e-01, 5.0794e-01, -2.7305e-01, 8.0609e-02, -1.0144e-02),
    12: (-10.807, 1.849e-01, -7.9611e-01, 1.2594e+00, -1.273e+00, 8.919e-01, -4.3954e-01, 1.4434e-01, -2.8021e-02, 2.3925e-03),
    13: (-36.614, 2.3691e-01, -8.8495e-01, 1.2383e+00, -1.2056e+00, 8.9657e-01, -4.809e-01, 1.658e-01, -3.2032e-02, 2.6105e-03),
    14: (-5.511, 7.1008e-02, -1.5853e-01, 3.9023e-03, 1.187e-01, -9.6135e-02, 3.6153e-02, -7.4099e-03, 8.0913e-04, -3.7411e-05),
    15: (-89.979, -4.6763e-01, 7.0728e-01, -9.1531e-01, 7.4519e-01, -3.6584e-01, 1.0904e-01, -1.9339e-02, 1.8806e-03, -7.7381e-05),
    16: (-19.379, -8.9838e-02, 6.1981e-02, -5.2482e-02, 3.2048e-02, -1.1927e-02, 2.6633e-03, -3.5034e-04, 2.5067e-05, -7.5281e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310227B2/embodiment-5")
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
