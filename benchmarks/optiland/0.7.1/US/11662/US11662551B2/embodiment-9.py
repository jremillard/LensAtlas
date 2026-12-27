"""US11662551B2/embodiment-9: miniature camera lens, 4 elements, 2.41 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.41 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.074, None),  # 1: stop
    (2.877, 0.99, (1.639, 23.5)),
    (16.263, 0.037, None),
    (INF, 0.278, None),
    (1.882, 0.308, (1.639, 23.5)),  # 5
    (2.159, 0.362, None),
    (-1.693, 0.561, (1.639, 23.5)),
    (-1.034, 0.025, None),
    (1.102, 0.455, (1.639, 23.5)),
    (0.765, 0.7, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.23, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-91.0, 4.0583e-01, -1.7338e+00, 5.7624e+00, -1.3296e+01, 1.8965e+01, -1.4894e+01, 4.8942e+00, 0.0, 0.0),
    3: (-1.0, -1.5843e-01, -1.1178e-02, 5.5219e-02, -9.5718e-02, 2.3511e-01, -2.9093e-01, 1.3105e-01, 0.0, 0.0),
    5: (-1.0, -2.2043e-01, -1.2233e-01, -1.7282e+00, 8.8233e+00, -2.5672e+01, 4.4158e+01, -4.3036e+01, 2.1989e+01, -4.5766e+00),
    6: (-1.0, 5.4948e-02, -4.5173e-01, 4.6281e-02, 1.2246e+00, -2.9423e+00, 3.5126e+00, -2.3623e+00, 8.4933e-01, -1.256e-01),
    7: (-1.96517, 4.0683e-01, -6.7892e-01, 8.6181e-01, -1.7179e-01, -7.7729e-01, 5.3285e-01, 1.5092e-01, -2.195e-01, 5.0276e-02),
    8: (-2.0, 1.0402e-01, -4.4571e-01, 1.8552e+00, -4.9037e+00, 7.9281e+00, -7.6605e+00, 4.2986e+00, -1.2811e+00, 1.5574e-01),
    9: (-2.0, -3.9442e-01, 1.6296e-01, -1.1473e-02, -2.8894e-02, 3.928e-03, 1.1314e-02, -6.7672e-03, 1.5374e-03, -1.2885e-04),
    10: (-2.0, -6.5853e-01, 6.5064e-01, -5.794e-01, 3.9954e-01, -1.9869e-01, 6.7168e-02, -1.4468e-02, 1.7788e-03, -9.4549e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662551B2/embodiment-9")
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
