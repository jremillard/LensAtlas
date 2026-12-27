"""US8456757B2/table-4: miniature camera lens, 5 elements, 4.71 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.71 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.60071, 0.639, (1.544, 55.9)),  # 1
    (7.258, 0.094, None),
    (INF, 0.068, None),  # 3: stop
    (-2.76794, 0.27, (1.634, 23.8)),
    (-17.9623, 0.046, None),  # 5
    (1.16535, 0.327, (1.544, 55.9)),
    (1.2407, 0.937, None),
    (-5.3106, 0.801, (1.544, 55.9)),
    (-1.13811, 0.387, None),
    (-1.15802, 0.33, (1.544, 55.9)),  # 10
    (-10.7296, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.484, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.900023, 9.78877e-03, -7.66527e-03, -1.6534e-02, 1.58617e-02, -3.53858e-02, 1.38294e-02),
    2: (-67.5424, -6.73365e-02, -7.53313e-02, 1.21066e-01, -5.75439e-02, -1.08275e-02, 1.09016e-02),
    4: (-42.8943, 1.0568e-01, -9.14044e-02, 1.92684e-01, -1.58917e-01, 8.01543e-02, -1.51031e-02),
    5: (-1.0, 2.46695e-01, -3.38592e-02, 3.95777e-02, 6.49619e-03, 3.23828e-03, 5.90004e-08),
    6: (-6.10502, 1.05143e-01, -1.4854e-01, 7.79783e-02, -1.60768e-02, 0.0, 0.0),
    7: (-4.29462, 6.76585e-02, -5.72895e-02, -1.11928e-02, 3.63719e-02, -1.70218e-02, 2.18399e-03),
    8: (2.18281, -6.28606e-02, 3.21617e-02, 1.23837e-02, -1.07833e-02, 1.87855e-03, 2.85031e-05),
    9: (-0.840932, 7.77123e-02, -2.54203e-02, 3.04279e-02, -8.71589e-03, 6.96299e-05, 1.53274e-04),
    10: (-2.28476, 9.97465e-02, -3.51022e-02, 6.53121e-03, -6.56417e-04, 4.42306e-05, -2.97078e-06),
    11: (-1.0, 2.15187e-02, -1.65993e-02, 3.40106e-03, -3.05098e-04, -1.97414e-05, 4.39164e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456757B2/table-4")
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
