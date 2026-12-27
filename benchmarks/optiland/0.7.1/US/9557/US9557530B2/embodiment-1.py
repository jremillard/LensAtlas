"""US9557530B2/embodiment-1: miniature camera lens, 6 elements, 3.59 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.59 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.185, None),  # 1: stop
    (1.701, 0.353, (1.544, 55.9)),
    (1.747, 0.104, None),
    (1.194, 0.258, (1.544, 55.9)),
    (1.745, 0.082, None),  # 5
    (2.218, 0.2, (1.544, 55.9)),
    (2.175, 0.254, None),
    (-11.788, 0.595, (1.544, 55.9)),
    (-1.555, 0.05, None),
    (-2.161, 0.539, (1.639, 23.5)),  # 10
    (23.51, 0.281, None),
    (1.236, 0.753, (1.535, 55.7)),
    (1.247, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.685, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.044694, -3.6406e-02, 8.5007e-02, -2.1816e-01, 3.3758e-01, -2.5767e-01, 2.5058e-02, 0.0),
    3: (-9.343, -9.6291e-02, -3.4372e-02, -6.8727e-02, 2.176e-01, -2.2263e-01, -4.8586e-02, 0.0),
    4: (-3.6943, -3.1499e-03, -1.083e-01, -4.3632e-01, 2.2024e-01, 3.8293e-01, -5.7653e-01, 0.0),
    5: (1.27, -1.5183e-01, 5.059e-02, -8.7959e-01, 3.7932e-01, 9.4894e-01, -6.9469e-01, 0.0),
    6: (3.0407, -4.4656e-01, 3.3078e-01, -9.4841e-01, 1.6792e+00, -1.0598e+00, 1.8243e-01, 0.0),
    7: (-11.685, -1.3346e-01, 3.6992e-02, -3.3161e-01, 1.4653e+00, -1.6747e+00, 5.8059e-01, 0.0),
    8: (-30.045, -1.8204e-02, -1.5403e-01, 4.5618e-01, -1.1852e+00, 1.82e+00, -1.1296e+00, 1.923e-01),
    9: (-5.8603, -1.9287e-01, -6.9609e-02, 1.2324e-01, 2.0168e-02, -2.943e-02, 3.5687e-03, 0.0),
    10: (-18.166, -3.4202e-01, 5.3098e-01, -1.2469e+00, 2.0099e+00, -1.6838e+00, 7.0849e-01, -1.3871e-01),
    11: (-49.998, -4.6654e-01, 8.1453e-01, -1.0546e+00, 8.9036e-01, -4.2588e-01, 1.0476e-01, -1.0354e-02),
    12: (-0.70654, -6.0137e-01, 5.1602e-01, -4.6121e-01, 2.8307e-01, -9.9408e-02, 1.8265e-02, -1.3804e-03),
    13: (-1.2811, -2.6076e-01, 1.419e-01, -6.4212e-02, 2.0179e-02, -4.0448e-03, 4.6146e-04, -2.2601e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557530B2/embodiment-1")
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
