"""US10571660B2/embodiment-5: wide-angle lens, 5 elements, 2.13 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.13 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.07, None),  # 1: stop
    (1.288, 0.327, (1.544, 55.9)),
    (4.504, 0.179, None),
    (-8.302, 0.362, (1.511, 56.8)),
    (-1.547, 0.223, None),  # 5
    (-0.473, 0.271, (1.669, 19.5)),
    (-0.644, 0.03, None),
    (1.268, 0.222, (1.669, 19.5)),
    (0.667, 0.03, None),
    (0.595, 0.446, (1.544, 55.9)),  # 10
    (1.195, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.98559, -4.49e-01, 8.3355e+00, -1.2012e+02, 9.4253e+02, -4.2395e+03, 1.0133e+04, -1.0048e+04),
    3: (-55.328, -1.7498e-02, -3.3776e+00, 1.7647e+01, -7.3105e+01, 1.4205e+02, -1.3223e+02, 8.6766e+01),
    4: (-68.97, -2.1518e-01, -7.1022e+00, 5.7429e+01, -3.1197e+02, 8.1693e+02, -9.0772e+02, 3.4741e+02),
    5: (-18.365, -9.1472e-01, -2.3392e-01, -2.8998e+00, 1.9931e+01, -3.8358e+01, 3.0028e+01, -8.1844e+00),
    6: (-2.4573, -6.6745e-01, -5.5249e+00, 3.7948e+01, -8.3454e+01, 7.7365e+01, -3.04e+01, 4.0495e+00),
    7: (-1.8709, -7.9434e-01, 2.0191e+00, -5.0517e+00, 2.2733e+01, -5.1827e+01, 5.1039e+01, -1.736e+01),
    8: (-7.0176, -1.1222e+00, 3.2949e+00, -5.8892e+00, 5.7294e+00, -3.1527e+00, 9.3611e-01, -1.1425e-01),
    9: (-5.1196, -8.2539e-01, 1.8658e+00, -2.5807e+00, 1.9403e+00, -7.8409e-01, 1.5883e-01, -1.2607e-02),
    10: (-4.8061, -2.0392e-01, 1.9965e-01, -2.0693e-01, 1.2776e-01, -4.1455e-02, 6.7079e-03, -4.2938e-04),
    11: (-7.849, 3.9592e-02, -2.2527e-01, 2.2652e-01, -1.1518e-01, 3.0891e-02, -4.1233e-03, 2.1562e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571660B2/embodiment-5")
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
