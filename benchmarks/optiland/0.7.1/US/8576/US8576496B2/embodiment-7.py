"""US8576496B2/embodiment-7: miniature camera lens, 2 elements, 2.71 mm, f/2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.71 / 2.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.036, None),  # 1: stop
    (1.702, 1.039, (1.632, 63.8)),
    (-8.265, 0.598, None),
    (-100.0, 0.893, (1.65, 21.4)),
    (3.071, 0.25, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.321, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.27697, -2.0635e-01, 2.0389e+00, -1.3263e+01, 3.9149e+01, -4.4747e+01, 0.0),
    3: (-30.0, -2.0594e-01, 2.0228e-01, -1.4088e+00, 2.3501e+00, -1.6112e+00, 0.0),
    4: (-1.0, -3.0661e-01, -2.0584e+00, 1.2897e+01, -4.804e+01, 8.6375e+01, -6.6689e+01),
    5: (1.7171, -2.2583e-01, 1.5342e-01, -1.8963e-01, 1.3839e-01, -5.8256e-02, 1.0472e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576496B2/embodiment-7")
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
