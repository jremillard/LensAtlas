"""US10073249B2/embodiment-5: miniature camera lens, 6 elements, 1.81 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.81 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.274, 0.216, (1.544, 55.9)),  # 1
    (-1.271, 0.05, None),
    (1.038, 0.311, (1.544, 55.9)),
    (1.358, 0.05, None),
    (INF, 0.07, None),  # 5: stop
    (1.058, 0.18, (1.64, 23.3)),
    (1.011, 0.131, None),
    (5.265, 0.481, (1.544, 55.9)),
    (-0.695, 0.07, None),
    (-0.492, 0.309, (1.64, 23.3)),  # 10
    (-0.595, 0.035, None),
    (1.144, 0.28, (1.544, 55.9)),
    (0.518, 0.4, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.319, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.6219, 3.8889e-02, 1.8407e-02, 6.0851e-02, -1.876e-02, 0.0, 0.0, 0.0),
    2: (-8.3896, 1.8487e-02, 1.04e-01, -2.3913e-02, 8.9207e-02, 0.0, 0.0, 0.0),
    3: (-1.0179, -2.1973e-01, 7.5934e-01, -4.9097e+00, 1.4777e+01, -1.7318e+01, -1.4193e+00, 0.0),
    4: (0.30638, -1.053e+00, 4.8112e-01, -2.5393e-01, -5.0623e-01, 2.9815e+00, -1.0239e+01, 0.0),
    6: (0.72036, -1.0918e+00, -1.4842e+00, -4.7024e+00, 2.5291e+01, -2.8001e+01, -1.7379e+01, 0.0),
    7: (-1.1247, -3.9996e-01, -2.0627e+00, 1.8743e+00, 1.2519e+01, -4.5312e+01, 3.5032e+01, 0.0),
    8: (20.0, -8.6736e-02, -6.5268e-01, 4.4745e+00, -9.7976e+00, -2.7318e-01, 3.9109e+01, -4.4634e+01),
    9: (-1.1484, 3.1551e-01, -5.2083e-01, 2.2735e+00, -6.4721e+00, 6.491e+00, 1.3672e+01, 0.0),
    10: (-3.0783, 4.836e-01, -1.6986e-01, 3.3415e+00, -1.9339e+01, 3.952e+01, -3.3541e+01, 9.8343e+00),
    11: (-4.7674, 8.9446e-02, 1.8429e+00, -5.1174e+00, 8.7798e+00, -8.6462e+00, 3.514e+00, -1.409e-01),
    12: (-0.44243, -1.629e+00, 3.9197e+00, -7.9753e+00, 1.0977e+01, -8.9203e+00, 3.8588e+00, -6.8905e-01),
    13: (-5.6966, -5.7132e-01, 1.1617e+00, -1.9172e+00, 2.0254e+00, -1.3215e+00, 4.8769e-01, -7.7288e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-5")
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
