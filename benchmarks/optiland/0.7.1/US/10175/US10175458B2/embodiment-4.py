"""US10175458B2/embodiment-4: miniature camera lens, 5 elements, 8.55 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.55 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.513, None),  # 1: stop
    (2.409, 1.07, (1.545, 56.1)),
    (-7.756, 0.191, None),
    (-2.995, 0.35, (1.639, 23.3)),
    (2.104, 0.084, None),  # 5
    (1.644, 0.785, (1.66, 20.4)),
    (-31.112, 0.162, None),
    (-1.779, 0.5, (1.66, 20.4)),
    (-3.256, 0.149, None),
    (2.8, 0.5, (1.544, 56)),  # 10
    (2.784, 4.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.12591, -8.2423e-03, 6.7924e-03, -5.8777e-03, 2.1902e-03, -3.2943e-04, 0.0),
    3: (-2.808, 3.1695e-02, 5.5186e-02, -1.082e-01, 7.5407e-02, -2.4094e-02, 2.9176e-03),
    4: (0.9691, 2.0831e-01, -1.5136e-01, 3.7095e-02, 1.9042e-02, -1.3248e-02, 2.1559e-03),
    5: (-1.3401, 7.3958e-02, -9.046e-02, 2.2936e-02, 1.0376e-02, -6.0129e-03, 4.5728e-04),
    6: (-0.33811, -1.1491e-01, 4.1347e-02, -3.9655e-03, -3.4758e-02, 2.7014e-02, -5.7006e-03),
    7: (-90.0, -5.6589e-02, -2.1011e-02, 1.2841e-01, -1.5851e-01, 8.4918e-02, -1.5999e-02),
    8: (-0.77648, 1.7107e-01, -6.539e-02, 7.3109e-02, -1.0005e-01, 6.403e-02, -1.4388e-02),
    9: (0.47175, 1.1975e-01, 6.4772e-02, -1.3807e-01, 1.0666e-01, -4.3274e-02, 7.9497e-03),
    10: (-19.896, -7.3974e-02, 1.3379e-02, -4.4419e-02, 5.5908e-02, -3.4803e-02, 8.4764e-03),
    11: (-22.382, -3.0675e-02, -5.2949e-02, 6.658e-02, -4.3533e-02, 1.4433e-02, -1.9149e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175458B2/embodiment-4")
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
