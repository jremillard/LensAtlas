"""US11460678B2/embodiment-7: wide-angle lens, 7 elements, 2.1 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.1 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (200.0, 0.53, (1.545, 56.1)),  # 1
    (1.339, 0.739, None),
    (2.582, 0.92, (1.639, 23.5)),
    (4.002, 0.226, None),
    (INF, -0.066, None),  # 5: stop
    (2.248, 0.529, (1.545, 56.1)),
    (-4.824, -0.036, None),
    (INF, 0.155, None),
    (4.886, 0.596, (1.544, 56)),
    (-2.852, 0.083, None),  # 10
    (-2.019, 0.385, (1.639, 23.5)),
    (19.936, 0.067, None),
    (INF, 0.173, None),
    (3.105, 0.766, (1.544, 56)),
    (-4.818, 0.035, None),  # 15
    (1.43, 0.58, (1.534, 55.9)),
    (0.978, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.399, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (99.0, 2.6081e-02, -7.2472e-03, 1.9015e-03, -3.4801e-04, 3.5027e-05, -1.3544e-06, 0.0, 0.0, 0.0),
    2: (-1.0, 4.8362e-02, 9.6222e-03, 3.718e-02, -6.1261e-02, 5.9761e-02, -2.0427e-02, 0.0, 0.0, 0.0),
    3: (0.0, -5.3675e-02, -1.6589e-03, 2.7472e-02, -2.3464e-02, -2.0813e-03, 2.7036e-03, 0.0, 0.0, 0.0),
    4: (-83.734, 8.2073e-02, -8.6224e-02, -2.1402e-01, 2.3118e+00, -5.1043e+00, 4.0276e+00, 0.0, 0.0, 0.0),
    6: (0.0, -1.1843e-01, 1.5959e-01, -2.956e-01, 2.9898e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.0459, -4.1057e-01, 3.3351e-01, -3.6903e-02, -3.9952e-01, 4.4996e-01, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.8113e-01, 2.4745e-01, -4.648e-01, 2.1392e+00, -4.3452e+00, 3.9162e+00, -1.285e+00, 0.0, 0.0),
    10: (0.0, -6.4486e-02, -5.622e-01, 7.7238e-01, 3.7564e-01, -2.5706e+00, 2.6878e+00, -8.6724e-01, 0.0, 0.0),
    11: (2.2263, -8.2811e-02, 3.6579e-02, -5.6434e-01, 3.0339e+00, -6.3812e+00, 5.6529e+00, -1.7745e+00, 0.0, 0.0),
    12: (0.0, -1.5017e-01, 5.2506e-02, 3.5029e-01, -6.3511e-01, 4.9595e-01, -1.8775e-01, 2.8096e-02, 0.0, 0.0),
    14: (0.0, 6.6513e-02, -3.585e-01, 6.2989e-01, -6.8576e-01, 4.7127e-01, -2.0348e-01, 5.2877e-02, -7.4305e-03, 4.2075e-04),
    15: (0.0, 1.0812e-01, -2.2529e-01, 3.9865e-01, -4.1179e-01, 2.4377e-01, -8.6063e-02, 1.791e-02, -2.0121e-03, 9.3075e-05),
    16: (-1.0, -3.1858e-01, 2.6797e-03, 2.5021e-01, -2.591e-01, 1.2852e-01, -3.601e-02, 5.8478e-03, -5.1621e-04, 1.9246e-05),
    17: (-1.0, -4.131e-01, 2.7164e-01, -1.3357e-01, 4.5591e-02, -1.0708e-02, 1.7015e-03, -1.7462e-04, 1.042e-05, -2.7413e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 14, 7: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-7")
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
