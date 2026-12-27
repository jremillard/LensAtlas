"""US11668898B2/embodiment-6: wide-angle lens, 5 elements, 2.83 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.83 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.161, None),  # 1: stop
    (1.488, 0.475, (1.545, 56.1)),
    (4.329, 0.26, None),
    (-166.518, 0.398, (1.544, 56)),
    (-3.771, -0.255, None),  # 5
    (INF, 0.366, None),
    (-1.991, 0.348, (1.66, 20.4)),
    (13.612, 0.118, None),
    (3.761, 0.748, (1.529, 45.4)),
    (-0.68, 0.079, None),  # 10
    (-17.847, 0.446, (1.534, 55.9)),
    (0.69, 0.7, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.253, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.9118, 1.0928e-01, 1.8549e-02, -3.8067e-01, 9.7302e-01, -1.0799e+00, 0.0, 0.0),
    3: (-90.0, 1.0503e-01, -6.2183e-01, 1.3672e+00, -2.9434e+00, 1.7153e+00, 0.0, 0.0),
    4: (-1.0, -2.3299e-01, 9.6441e-01, -9.6691e+00, 3.5419e+01, -6.7825e+01, 4.7599e+01, 0.0),
    5: (-2.6567, -1.7275e-01, -8.1675e-01, 1.434e+00, -3.7219e+00, 5.0161e+00, -2.2217e+00, 0.0),
    7: (3.6561, -2.2891e-01, -8.6549e-01, 3.1409e+00, -7.3572e+00, 1.1121e+01, -6.2525e+00, 0.0),
    8: (-1.0, -4.0484e-01, 2.4461e-01, -3.2914e-01, 6.558e-01, -5.924e-01, 1.9922e-01, 0.0),
    9: (-89.899, -5.6954e-02, 7.728e-02, -4.6708e-01, 8.2301e-01, -7.1452e-01, 3.0629e-01, -5.0807e-02),
    10: (-4.1676, -2.2956e-01, 5.7144e-01, -8.314e-01, 7.2145e-01, -3.4152e-01, 8.2151e-02, -7.9174e-03),
    11: (-88.463, -9.3445e-02, -1.3534e-01, 1.6591e-01, -6.709e-02, 1.226e-02, -8.6561e-04, 0.0),
    12: (-5.2906, -1.2448e-01, 6.4389e-02, -2.5148e-02, 6.7609e-03, -1.1843e-03, 1.1989e-04, -5.3021e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-6")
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
