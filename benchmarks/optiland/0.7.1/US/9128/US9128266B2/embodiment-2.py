"""US9128266B2/embodiment-2: miniature camera lens, 5 elements, 2.71 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.71 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (1.376, 0.2, (1.64, 23.3)),
    (1.168, 0.054, None),
    (2.415, 0.432, (1.544, 55.9)),
    (-1.87, 0.03, None),  # 5
    (2.946, 0.2, (1.64, 23.3)),
    (1.635, 0.453, None),
    (-0.716, 0.36, (1.57, 57)),
    (-0.79, 0.03, None),
    (0.895, 0.35, (1.535, 55.7)),  # 10
    (0.851, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.746, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.0972, -1.972e-02, -3.8022e-01, -1.2022e+00, 4.4797e+00, -5.8941e+00, 0.0, 0.0),
    3: (-3.1534, 1.371e-02, -2.751e-02, -2.1266e+00, 2.396e+00, -1.6654e+00, 0.0, 0.0),
    4: (-23.775, 2.3685e-01, 1.5137e-01, -1.4975e+00, 1.7788e+00, 1.3747e+00, -3.0894e+00, 0.0),
    5: (-14.11, -1.898e-01, -2.7747e+00, 2.7818e+01, -1.2866e+02, 3.1989e+02, -3.8998e+02, 1.8214e+02),
    6: (0.99425, -3.2704e-01, 5.2167e-02, 2.6119e-01, -2.2179e+00, 5.9858e+00, -5.1797e+00, 7.3626e-11),
    7: (-4.8151, -1.6263e-01, 1.9057e-01, -1.0802e+00, 2.3959e+00, -2.2354e+00, 6.7507e-01, 1.0513e-09),
    8: (-6.4287, -6.0175e-01, 1.2319e+00, -6.8773e+00, 2.196e+01, -2.7247e+01, 1.2703e+01, -1.1096e+00),
    9: (-1.3915, 4.2602e-01, -3.9844e+00, 1.5276e+01, -3.6801e+01, 5.3036e+01, -3.8969e+01, 1.1166e+01),
    10: (-3.7564, -2.5909e-01, -3.7683e-01, 1.1248e+00, -1.4507e+00, 1.0799e+00, -4.483e-01, 7.8541e-02),
    11: (-5.2932, -3.8193e-02, -4.7818e-01, 8.1339e-01, -7.219e-01, 3.6496e-01, -9.9626e-02, 1.1246e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9128266B2/embodiment-2")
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
