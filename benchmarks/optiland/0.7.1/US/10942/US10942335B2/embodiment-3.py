"""US10942335B2/embodiment-3: wide-angle lens, 7 elements, 3.54 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.54 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.525, 0.426, (1.56, 61)),  # 1
    (5.133, 0.143, None),
    (INF, 0.169, None),  # 3: stop
    (-13.781, 0.544, (1.544, 56)),
    (-1.915, -0.298, None),  # 5
    (INF, 0.318, None),
    (-10.199, 0.25, (1.582, 30.2)),
    (4.77, 0.202, None),
    (-200.0, 0.453, (1.544, 56)),
    (-32.957, 0.324, None),  # 10
    (-1.492, 0.828, (1.544, 56)),
    (-1.162, 0.02, None),
    (66.42, 0.412, (1.68, 18.4)),
    (3.816, 0.02, None),
    (1.505, 1.211, (1.534, 55.9)),  # 15
    (1.54, 0.8, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.253, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.12121, 1.5672e-02, -1.1495e-01, 2.7554e-01, -3.7205e-01, 2.3074e-01, -5.4093e-02, 0.0, 0.0, 0.0),
    2: (18.281, -4.6069e-02, 3.5392e-02, -1.1258e-01, -3.1966e-02, 1.9746e-01, -1.1189e-01, 0.0, 0.0, 0.0),
    4: (-57.939, -6.6984e-02, 1.4955e-01, -7.3284e-01, 1.6172e+00, -1.8597e+00, 8.3216e-01, 0.0, 0.0, 0.0),
    5: (-34.169, -4.2384e-01, 9.8616e-01, -2.3327e+00, 3.2203e+00, -2.3928e+00, 7.2205e-01, 0.0, 0.0, 0.0),
    7: (-70.391, 1.266e-02, -4.407e-01, 1.3284e+00, -3.1669e+00, 4.1922e+00, -2.8844e+00, 7.9114e-01, 0.0, 0.0),
    8: (-83.492, -2.4084e-02, 3.8289e-02, -8.2893e-02, 4.441e-02, 6.7726e-03, -1.1597e-02, 2.3741e-03, 0.0, 0.0),
    9: (-90.0, -9.9782e-02, 9.7017e-02, -2.865e-01, 3.6113e-01, -1.9874e-01, 5.043e-02, -4.8505e-03, 0.0, 0.0),
    10: (-90.0, -5.4436e-02, 1.5502e-01, -2.2854e-01, 1.8175e-01, -8.4487e-02, 2.0222e-02, -1.8744e-03, 0.0, 0.0),
    11: (-7.0521, -3.3715e-01, 6.71e-01, -6.7715e-01, 5.0687e-01, -2.9436e-01, 1.1915e-01, -3.0291e-02, 4.3042e-03, -2.6051e-04),
    12: (-1.6208, -4.8889e-02, 1.1312e-04, 4.0612e-02, -4.6346e-02, 2.7885e-02, -9.3919e-03, 1.8126e-03, -1.9239e-04, 8.9102e-06),
    13: (-90.0, 1.977e-01, -1.6341e-01, 7.4511e-02, -2.2624e-02, 4.842e-03, -7.4518e-04, 7.7738e-05, -4.7742e-06, 1.2734e-07),
    14: (-21.925, 2.0127e-01, -1.6364e-01, 6.908e-02, -1.814e-02, 3.0641e-03, -3.3221e-04, 2.2263e-05, -8.3652e-07, 1.344e-08),
    15: (-0.96056, -9.7854e-02, 2.7769e-02, -9.1111e-03, 2.1271e-03, -3.023e-04, 2.5838e-05, -1.3032e-06, 3.5826e-08, -4.1466e-10),
    16: (-2.6822, -7.1544e-02, 2.7685e-02, -6.8271e-03, 1.07e-03, -1.0867e-04, 7.1729e-06, -2.9774e-07, 7.0477e-09, -7.2258e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10942335B2/embodiment-3")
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
