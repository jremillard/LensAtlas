"""US8878975B2/embodiment-10: miniature camera lens, 4 elements, 2.29 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.29 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.053, None),  # 1: stop
    (1.31523, 0.424, (1.544, 55.9)),
    (-35.7143, 0.189, None),
    (-8.0645, 0.353, (1.64, 23.3)),
    (4.4431, 0.16, None),  # 5
    (-2.28355, 0.533, (1.535, 56.3)),
    (-0.52303, 0.03, None),
    (3.7738, 0.38, (1.535, 56.3)),
    (0.53579, 0.5, None),
    (INF, 0.15, (1.517, 64.2)),  # 10
    (INF, 0.358, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.77933, -3.07601e-02, -2.40251e-01, -3.98509e-01, -2.80753e+00, 0.0, 0.0, 0.0),
    3: (1.0, -5.25746e-01, -7.56583e-01, 7.31066e-01, -6.09348e-01, 0.0, 0.0, 0.0),
    4: (-20.0, -7.67155e-01, 2.78844e-02, -4.71066e+00, 2.80583e+01, -3.14936e+01, 0.0, 0.0),
    5: (1.0, -1.97613e-01, 2.08185e-01, -9.69476e-01, 2.05625e+00, 0.0, 0.0, 0.0),
    6: (-1.85524, 2.50881e-01, 7.97272e-02, 3.11408e+00, -2.21498e+01, 5.68342e+01, -7.10715e+01, 3.64912e+01),
    7: (-3.24063, -2.34756e-01, 1.68561e-01, 1.85265e+00, -2.72228e+00, -7.03691e-01, 3.52079e+00, -1.79025e+00),
    8: (-20.0, -3.78338e-01, 5.30853e-01, -6.10509e-01, 4.12563e-01, -1.86642e-01, 1.12849e-01, -4.14538e-02),
    9: (-5.24407, -3.61337e-01, 6.11547e-01, -7.99002e-01, 6.69024e-01, -3.42737e-01, 9.68654e-02, -1.14766e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-10")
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
