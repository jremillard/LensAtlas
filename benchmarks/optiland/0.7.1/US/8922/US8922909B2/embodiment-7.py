"""US8922909B2/embodiment-7: miniature camera lens, 5 elements, 3.68 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.68 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (2.012, 0.436, (1.535, 55.7)),
    (-25.469, 0.05, None),
    (2.298, 0.254, (1.632, 23.4)),
    (1.385, 0.255, None),  # 5
    (-76.015, 0.626, (1.544, 55.9)),
    (-2.521, 0.462, None),
    (-0.639, 0.274, (1.632, 23.4)),
    (-1.026, 0.12, None),
    (1.197, 0.946, (1.53, 55.8)),  # 10
    (1.654, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.607, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0985, -1.1948e-02, 6.418e-03, 2.6365e-03, -1.0066e-01, 2.0893e-01, -2.3061e-01, 7.1642e-02),
    3: (-20.0, 2.3013e-02, 3.1108e-02, -2.4973e-02, -2.128e-01, 2.6725e-01, -2.2442e-01, 7.2963e-02),
    4: (-22.04, 3.4069e-02, -3.6851e-02, -8.1375e-02, -8.0588e-03, -5.2836e-02, 1.7242e-02, 3.1773e-03),
    5: (-6.8049, 5.6952e-02, -1.7033e-02, -4.3544e-01, 1.5359e+00, -2.9469e+00, 2.691e+00, -9.1639e-01),
    6: (4.9998, -5.6174e-02, 1.0565e-04, 1.3478e-02, -2.0089e-02, -3.4103e-02, 3.0073e-01, -1.9693e-01),
    7: (3.4239, 1.7321e-02, -1.4315e-01, 4.2555e-01, -6.7529e-01, 6.311e-01, -2.2866e-01, 2.8e-02),
    8: (-3.7767, -2.4247e-01, 2.6422e-01, -4.6064e-02, -3.9482e-02, 1.4348e-02, 2.4177e-02, -1.6301e-02),
    9: (-0.79012, 1.0547e-01, 8.7983e-03, 3.4007e-02, -2.6062e-03, -4.9075e-03, -1.6316e-03, 7.604e-04),
    10: (-11.2, -1.043e-01, 5.1734e-02, -3.0814e-02, 1.0585e-02, -1.5848e-03, 7.8519e-05, 2.7386e-07),
    11: (-8.7374, -4.9839e-02, 1.2179e-02, -3.9452e-03, 5.7216e-04, 5.8795e-06, -1.1856e-05, 1.0125e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922909B2/embodiment-7")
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
