"""US11668907B2/embodiment-11: miniature camera lens, 6 elements, 7.23 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 7.23 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.93, None),  # 1
    (2.0, 1.152, (1.544, 56)),
    (-26.104, 0.152, None),
    (8.549, 0.417, (1.73, 16.5)),
    (4.304, 0.447, None),  # 5
    (16.654, 0.288, (1.534, 55.9)),
    (4.814, 0.266, None),
    (INF, 0.451, None),  # 8: stop
    (-24.528, 0.215, (1.562, 44.6)),
    (4.652, 1.25, None),  # 10
    (-4.318, 0.602, (1.7, 17.5)),
    (-1.94, 0.067, None),
    (-1.671, 0.302, (1.544, 56)),
    (-7.754, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.50509, 2.9008e-03, -1.2843e-02, 2.529e-02, -2.1001e-02, 9.5291e-03, -2.3662e-03, 2.5915e-04, 0.0, 0.0),
    3: (-62.184, -2.0984e-01, 5.3544e-01, -6.215e-01, 4.1052e-01, -1.5909e-01, 3.3973e-02, -3.0791e-03, 0.0, 0.0),
    4: (-36.341, -3.0687e-01, 9.6174e-01, -1.3013e+00, 1.0005e+00, -4.5394e-01, 1.16e-01, -1.3145e-02, 0.0, 0.0),
    5: (-5.997, -1.6596e-01, 7.9646e-01, -1.1686e+00, 9.462e-01, -4.716e-01, 1.8434e-01, -4.7852e-02, 0.0, 0.0),
    6: (90.0, 3.7368e-02, 6.1545e-01, -1.3881e+00, 1.7744e+00, -1.4444e+00, 8.0944e-01, -2.5936e-01, 0.0, 0.0),
    7: (24.713, -1.8405e-02, 5.2781e-01, -1.7724e+00, 3.1928e+00, -3.8154e+00, 2.8197e+00, -1.0664e+00, 0.0, 0.0),
    9: (8.7811, -2.7294e-01, -7.9169e-01, 6.0213e+00, -2.4241e+01, 5.8894e+01, -8.6598e+01, 7.0511e+01, -2.4519e+01, 0.0),
    10: (-50.308, -1.8692e-01, 4.6996e-02, 2.6977e-01, -1.705e-01, -1.1885e+00, 3.1384e+00, -3.4179e+00, 1.7921e+00, -3.7365e-01),
    11: (1.8756, -5.3663e-02, 1.9609e-01, -4.4883e-01, 5.7175e-01, -4.2706e-01, 1.9528e-01, -5.4253e-02, 8.4616e-03, -5.7033e-04),
    12: (-0.14671, 2.9067e-02, 2.577e-02, -7.3801e-02, 6.3523e-02, -2.4589e-02, 4.5425e-03, -3.2022e-04, 0.0, 0.0),
    13: (-0.44428, 1.2749e-02, -1.4966e-01, 4.707e-01, -5.7412e-01, 3.8028e-01, -1.4763e-01, 3.3676e-02, -4.1905e-03, 2.1965e-04),
    14: (-87.666, -2.6562e-01, 1.5989e-01, 7.5597e-02, -1.7284e-01, 1.1509e-01, -4.0905e-02, 8.3234e-03, -9.1178e-04, 4.1417e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-11")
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
