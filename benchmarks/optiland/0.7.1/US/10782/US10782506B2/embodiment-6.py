"""US10782506B2/embodiment-6: miniature camera lens, 6 elements, 1.24 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.24 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.262, 0.75, (1.835, 42.7)),  # 1
    (1.999, 0.839, None),
    (-1.523, 0.736, (1.544, 56)),
    (-1.166, 0.03, None),
    (1.826, 0.31, (1.544, 56)),  # 5
    (4.813, 0.002, None),
    (INF, 0.339, None),  # 7: stop
    (2.289, 0.844, (1.544, 56)),
    (-0.936, 0.152, None),
    (-0.312, 0.228, (1.66, 20.4)),  # 10
    (-0.828, 0.03, None),
    (0.529, 0.34, (1.544, 56)),
    (1.172, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.291, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.9335, -1.0763e-01, 2.1921e-01, -1.0601e-01, 1.0217e-02, 0.0),
    4: (-0.32088, 4.3118e-01, -1.9142e-01, 1.5723e-01, 3.8311e-01, 0.0),
    5: (-0.29557, -6.4719e-02, 1.0698e-01, -6.8161e-01, 0.0, 0.0),
    6: (58.433, -9.6105e-01, 1.0642e+00, -1.7274e+00, 0.0, 0.0),
    8: (-11.793, -3.2419e-01, 4.8745e-01, -3.8016e+00, 5.2937e+00, 0.0),
    9: (-0.80797, 4.5509e-03, -3.5305e+00, 1.2224e+01, -1.7407e+01, 9.6546e+00),
    10: (-3.2414, -1.6387e+00, 5.08e+00, -7.4846e+00, 6.2495e+00, -2.4899e+00),
    11: (-4.5791, -4.455e-01, 2.1965e+00, -3.2512e+00, 2.306e+00, -6.6621e-01),
    12: (-6.441, 5.6089e-02, -5.0549e-01, 4.1099e-01, -1.0649e-01, 5.6796e-03),
    13: (-0.7577, -2.7169e-01, -1.2904e-01, 1.7761e-01, -8.2823e-02, 1.6374e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782506B2/embodiment-6")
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
