"""US11099358B2/embodiment-9: wide-angle lens, 6 elements, 2.39 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.39 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.666, 0.301, (1.545, 56.1)),  # 1
    (3.064, 0.537, None),
    (INF, 0.012, None),  # 3: stop
    (3.411, 0.802, (1.545, 56.1)),
    (-1.261, -0.075, None),  # 5
    (INF, 0.105, None),
    (2.978, 0.24, (1.639, 23.5)),
    (1.377, 0.319, None),
    (-10.368, 1.113, (1.544, 56)),
    (-0.938, 0.052, None),  # 10
    (-7.829, 0.31, (1.614, 26)),
    (-11.153, 0.218, None),
    (-8.912, 0.32, (1.584, 28.2)),
    (1.206, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.262, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (90.0, 2.8886e-01, -2.0271e-01, 1.5065e-01, -6.4392e-02, -3.8128e-03, 4.534e-03, 0.0, 0.0, 0.0),
    2: (7.4556, 4.21e-01, 4.1277e-02, -8.221e-01, 2.8657e+00, -3.421e+00, 1.2647e+00, 0.0, 0.0, 0.0),
    4: (-10.297, 4.4363e-02, 2.7531e-02, -7.732e-01, 1.6839e+00, -2.1694e+00, 0.0, 0.0, 0.0, 0.0),
    5: (-1.2859, -3.1499e-02, 1.1419e-01, -9.5045e-01, 1.3376e+00, -8.4112e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-19.031, -3.4443e-01, 9.7619e-01, -2.8799e+00, 4.7746e+00, -4.5421e+00, 1.9149e+00, 0.0, 0.0, 0.0),
    8: (-3.5384, -3.4111e-01, 8.5034e-01, -1.6601e+00, 2.0387e+00, -1.4251e+00, 4.3846e-01, 0.0, 0.0, 0.0),
    9: (-78.105, 5.3126e-02, 5.111e-02, -1.6683e-01, 2.3338e-01, -1.6816e-01, 5.6597e-02, -6.2668e-03, 0.0, 0.0),
    10: (-1.1036, 2.1193e-01, 9.4021e-04, -3.8264e-01, 5.429e-01, -3.8819e-01, 1.5138e-01, -2.4416e-02, 0.0, 0.0),
    11: (22.358, -1.8411e-01, 6.4374e-01, -9.4437e-01, 6.3757e-01, -2.1859e-01, 1.6574e-02, 6.6446e-03, 0.0, 0.0),
    12: (19.084, -2.4812e-01, 6.4062e-01, -7.4702e-01, 4.6234e-01, -1.6375e-01, 3.3522e-02, -3.7076e-03, 1.7224e-04, 0.0),
    13: (13.423, -1.1296e-01, -5.1086e-02, 9.8075e-02, -4.2139e-02, 7.8976e-03, -5.2681e-04, -2.5077e-05, 3.7024e-06, 0.0),
    14: (-0.94602, -3.9655e-01, 2.6782e-01, -1.4928e-01, 6.1612e-02, -1.7686e-02, 3.335e-03, -3.8843e-04, 2.5243e-05, -7.0196e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11099358B2/embodiment-9")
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
