"""US8964308B2/embodiment-9: miniature camera lens, 5 elements, 3.21 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.21 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.308, 0.526, (1.544, 55.9)),  # 1
    (-2.174, 0.03, None),
    (INF, 0.073, None),  # 3: stop
    (-10.052, 0.23, (1.64, 23.3)),
    (2.688, 0.367, None),  # 5
    (1.476, 0.29, (1.544, 55.9)),
    (2.345, 0.291, None),
    (-1.961, 0.424, (1.544, 55.9)),
    (-2.197, 0.163, None),
    (2.44, 0.816, (1.535, 56.3)),  # 10
    (1.279, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.6243, -7.5639e-02, 1.7537e-01, -1.5946e+00, 3.6539e+00, -3.9953e+00, 1.6567e+00),
    2: (-11.886, -1.344e-01, 8.7712e-02, 1.7245e-01, -1.3908e+00, 2.181e+00, -1.1136e+00),
    4: (-86.51, 6.5045e-02, 7.2244e-01, -1.554e+00, 1.3403e+00, 7.2879e-01, -7.6651e-01),
    5: (-10.789, -1.2309e-01, 8.7082e-01, -1.7245e+00, 9.4994e-01, 1.7509e+00, -1.2268e+00),
    6: (-2.6676, -2.2088e-01, 3.2256e-01, -1.699e+00, 4.561e+00, -7.1822e+00, 4.192e+00),
    7: (1.0, -1.2312e-01, -4.4933e-01, 1.0195e+00, -1.6176e+00, 1.1548e+00, -2.2875e-01),
    8: (-8.4436, -2.0883e-02, -4.8785e-01, 5.1298e-01, 9.6554e-01, -1.467e+00, 5.1529e-01),
    9: (0.17005, -4.2336e-01, 6.5106e-01, -9.5543e-01, 1.3735e+00, -9.156e-01, 2.0271e-01),
    10: (-31.566, -5.7603e-01, 2.5913e-01, 7.6184e-02, -1.3303e-01, 1.7012e-02, -1.9352e-02),
    11: (-4.2876, -2.3991e-01, 1.7397e-01, -9.3625e-02, 3.1727e-02, -6.5171e-03, 5.9345e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-9")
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
