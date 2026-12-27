"""US7738186B2/embodiment-2: miniature camera lens, 4 elements, 3.48 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.48 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.35154, 0.577, (1.543, 56.5)),
    (-4.0053, 0.07, None),
    (-4.2563, 0.424, (1.583, 30.2)),
    (3.3154, 0.52, None),  # 5
    (-2.57121, 0.49, (1.543, 56.5)),
    (-3.1761, 0.05, None),
    (2.14689, 0.97, (1.53, 55.8)),
    (1.62106, 0.3, None),
    (INF, 0.3, (1.517, 64.1)),  # 10
    (INF, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.380232, -1.13523e-02, -1.07252e-01, 1.74057e-02, -7.96267e-01, 0.0, 0.0, 0.0),
    3: (0.0, -2.63415e-01, -3.23118e-01, -4.47433e-01, 1.47164e+00, 0.0, 0.0, 0.0),
    4: (0.0, -2.28186e-01, -2.71303e-01, -3.48195e-01, 2.39319e+00, 0.0, 0.0, 0.0),
    5: (-9.956, 1.12339e-01, -1.60965e-01, 3.92431e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-28.3012, 1.65439e-02, -3.20743e-01, 4.72536e-02, 6.50861e-01, -1.38987e+00, 8.01233e-01, -4.80765e-02),
    7: (-1.18242, -1.73348e-01, 1.31254e-01, -6.18286e-02, -8.80875e-03, 3.0347e-02, 1.71781e-02, -2.17215e-02),
    8: (-19.3924, -2.81918e-01, 1.28797e-01, -1.44657e-02, 6.06841e-03, -1.35502e-03, -9.89564e-04, -4.62849e-04),
    9: (-5.15358, -1.06309e-01, 3.15016e-02, -5.98672e-03, -5.42676e-04, -3.50963e-05, 1.97629e-04, -3.61111e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7738186B2/embodiment-2")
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
