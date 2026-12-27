"""US10031317B2/embodiment-6: miniature camera lens, 3 elements, 3.74 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.74 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.019, 0.897, (1.544, 55.9)),  # 1
    (-29.138, 0.043, None),
    (INF, 0.04, None),  # 3: stop
    (-21.304, 0.398, (1.65, 21.4)),
    (1.942, 0.386, None),  # 5
    (-1.327, 0.913, (1.65, 21.5)),
    (-1.878, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.664, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.84746, 6.0185e-02, 2.318e-01, -7.1377e-01, 1.2625e+00, -8.3928e-01, 0.0),
    2: (89.755, -4.0702e-02, 1.9275e-02, -2.0031e-01, -1.1922e+00, 2.3049e+00, 0.0),
    4: (29.088, -3.5025e-02, 1.8905e-02, 1.639e-01, -2.7786e+00, 5.039e+00, 0.0),
    5: (-90.0, 1.8765e+00, -1.6625e+01, 1.2879e+02, -5.5827e+02, 1.2666e+03, -1.0836e+03),
    6: (2.0093, -1.6625e-01, -5.7407e-01, 3.3326e+00, -1.1696e+01, 1.8123e+01, 2.3398e+01),
    7: (-0.9333, -5.271e-02, -2.7752e-01, 8.3666e-01, -1.4095e+00, 1.1764e+00, -3.8722e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031317B2/embodiment-6")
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
