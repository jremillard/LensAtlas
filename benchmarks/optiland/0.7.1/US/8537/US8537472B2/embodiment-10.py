"""US8537472B2/embodiment-10: miniature camera lens, 5 elements, 3.59 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.59 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.5516, 0.406, (1.544, 55.9)),  # 1
    (-24.4893, -0.01, None),
    (INF, 0.677, None),  # 3: stop
    (3.8338, 0.33, (1.64, 23.3)),
    (2.94277, 0.135, None),  # 5
    (-17.6991, 0.3, (1.64, 23.3)),
    (7.5547, 0.135, None),
    (10.923, 1.312, (1.544, 55.9)),
    (-0.73274, 0.057, None),
    (4.0931, 0.425, (1.544, 55.9)),  # 10
    (0.62603, 0.9, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.493, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.18425, -4.60734e-02, 3.41124e-02, -2.56412e-01, 5.31515e-01, -6.21989e-01, 2.83321e-01),
    2: (-1.0, -7.70708e-02, 5.6457e-02, -7.16291e-01, 2.80501e+00, -5.00942e+00, 3.27789e+00),
    4: (-1.0, -2.09209e-01, 1.16666e-02, -3.89221e-02, 5.64413e-02, -2.33985e-01, 1.93744e-01),
    5: (-1.0, -2.15648e-01, -4.28266e-02, -7.15111e-03, -2.64954e-02, 2.67664e-02, 1.50937e-02),
    6: (-20.0, -2.81577e-02, -6.06236e-02, -4.823e-02, 4.92862e-02, 3.45365e-02, -2.06003e-02),
    7: (-15.828, 5.51189e-03, 1.70517e-02, -1.74431e-02, 4.72421e-03, -3.51883e-03, 1.23652e-03),
    8: (-1.0, 3.8269e-03, 1.12619e-02, -2.00925e-02, 1.44161e-02, -5.9454e-03, 1.00213e-03),
    9: (-4.15836, -9.87627e-02, 3.8472e-02, -1.25299e-02, 5.39862e-03, 1.15447e-05, -1.66892e-04),
    10: (-1.0, -1.05404e-01, -1.92434e-02, 2.54403e-02, -6.85457e-03, 4.2034e-05, 1.63433e-04),
    11: (-4.40987, -7.06235e-02, 1.50463e-02, -2.4681e-03, 2.71935e-04, -5.04412e-05, 7.14984e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8537472B2/embodiment-10")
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
