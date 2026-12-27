"""US8947790B2/embodiment-1: miniature camera lens, 5 elements, 3.65 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.343, None),  # 1: stop
    (1.406, 0.485, (1.544, 55.9)),
    (2.446, 0.044, None),
    (1.928, 0.236, (1.64, 23.3)),
    (2.011, 0.488, None),  # 5
    (-6.165, 0.36, (1.544, 55.9)),
    (-3.71, 0.514, None),
    (-14.066, 0.326, (1.64, 23.3)),
    (22.835, 0.08, None),
    (1.764, 0.909, (1.544, 55.9)),  # 10
    (1.461, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.016692, -8.4424e-03, 1.0176e-01, -2.4174e-01, 3.2567e-01, -1.9644e-01, 4.5306e-02, 5.0001e-11),
    3: (-29.895, -1.0637e-01, -1.1492e-01, 8.1258e-01, -1.3854e+00, 1.2127e+00, -4.8494e-01, -3.1864e-11),
    4: (-7.8868, -2.4596e-01, 5.2906e-02, 7.0224e-01, -1.1871e+00, 9.4909e-01, -3.8949e-01, 2.8185e-11),
    5: (-1.1563, -4.7355e-02, -1.1556e-02, 3.1143e-01, -3.5347e-02, -3.316e-01, 2.9033e-01, -1.1774e-11),
    6: (-11.015, -9.8092e-02, -2.0964e-01, -1.5121e-01, 2.0761e+00, -5.0602e+00, 5.2835e+00, -1.9217e+00),
    7: (-4.9641, -9.1184e-02, -6.9113e-02, -5.8524e-01, 1.9208e+00, -2.652e+00, 1.7493e+00, -4.1858e-01),
    8: (4.8928, 3.6616e-01, -6.3253e-01, 5.8376e-01, -3.928e-01, 1.5517e-01, -3.0629e-02, 2.3466e-03),
    9: (-8.2426, 1.524e-01, -1.8488e-01, 9.2118e-02, -3.7993e-02, 1.221e-02, -2.1742e-03, 1.5075e-04),
    10: (-3.5722, -3.2968e-01, 2.0156e-01, -7.2026e-02, 1.6716e-02, -2.4316e-03, 1.9957e-04, -7.0281e-06),
    11: (-3.6379, -1.5137e-01, 8.4458e-02, -3.8323e-02, 1.1308e-02, -1.9643e-03, 1.795e-04, -6.604e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8947790B2/embodiment-1")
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
