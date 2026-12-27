"""US11137577B2/embodiment-3: miniature camera lens, 6 elements, 6.61 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.61 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.612, None),  # 1: stop
    (1.567, 0.898, (1.56, 57)),
    (8.426, 0.217, None),
    (11.875, 0.177, (1.66, 20.4)),
    (3.321, 0.32, None),  # 5
    (-43.29, 0.306, (1.639, 23.3)),
    (70.253, 1.516, None),
    (-7.256, 0.44, (1.534, 55.9)),
    (2.87, 0.152, None),
    (7.308, 0.654, (1.669, 19.4)),  # 10
    (-103.093, 0.039, None),
    (158.904, 0.43, (1.544, 56)),
    (-20.849, 0.196, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.498, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1387, 6.3682e-03, 1.1379e-03, 7.0029e-03, -4.9569e-03, 3.0629e-03, 0.0, 0.0),
    3: (34.372, 3.3344e-03, -4.4911e-02, 1.7704e-01, -2.2929e-01, 1.4307e-01, -3.9067e-02, 0.0),
    4: (89.631, -6.3921e-02, 1.0621e-02, 5.482e-01, -1.0156e+00, 7.2505e-01, -2.0514e-01, 0.0),
    5: (-3.7776, -4.9805e-02, 1.2514e-01, 3.9811e-01, -5.9215e-01, 2.387e-01, 0.0, 0.0),
    6: (-99.0, 1.1712e-02, -1.9049e-03, 4.3199e-01, -6.7279e-01, 4.5896e-01, -1.2854e-01, 0.0),
    7: (90.0, 5.4184e-02, 5.354e-02, 9.1157e-02, -1.4234e-01, 9.3603e-02, -2.952e-02, 0.0),
    8: (11.642, -9.8698e-02, -1.0717e-02, 4.4529e-02, -2.0254e-02, -2.3607e-03, 3.4047e-03, -5.5586e-04),
    9: (-1.1783, -1.7414e-01, 1.0901e-01, -5.2181e-02, 1.4468e-02, -2.1867e-03, 1.5315e-04, -3.02e-06),
    10: (-50.593, -1.1945e-01, 1.4259e-01, -9.2291e-02, 3.2323e-02, -6.3114e-03, 6.5624e-04, -2.8936e-05),
    11: (-99.0, -8.561e-02, 7.0227e-02, -3.2433e-02, 7.4634e-03, -7.9867e-04, 2.7265e-05, 5.4325e-07),
    12: (-99.0, -3.17e-02, 6.9423e-03, -9.9831e-04, 6.5041e-05, 0.0, 0.0, 0.0),
    13: (49.861, -4.4525e-02, 1.4625e-02, -2.2955e-03, 1.2975e-04, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-3")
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
