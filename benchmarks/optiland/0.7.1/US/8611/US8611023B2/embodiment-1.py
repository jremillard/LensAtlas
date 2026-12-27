"""US8611023B2/embodiment-1: miniature camera lens, 5 elements, 3.55 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.55 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (1.92773, 0.753, (1.544, 55.9)),
    (-4.2137, 0.149, None),
    (-11.4055, 0.252, (1.634, 23.8)),
    (2.77934, 0.265, None),  # 5
    (5.1028, 0.389, (1.634, 23.8)),
    (4.5657, 0.142, None),
    (15.7431, 1.062, (1.544, 55.9)),
    (-0.84288, 0.221, None),
    (-3.6667, 0.25, (1.535, 56.3)),  # 10
    (0.91358, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.9321, 1.64303e-01, -2.24666e-01, 1.93191e-01, -1.58293e-01, 3.40938e-02, -2.44535e-02),
    3: (-20.0, -6.57932e-02, -8.85165e-02, 1.20674e-03, 8.5358e-02, -8.40824e-02, 1.76471e-03),
    4: (-9.9056, -6.2085e-02, -1.29552e-01, 3.58122e-01, -6.91662e-01, 8.26486e-01, -3.89736e-01),
    5: (-9.77634, -5.59155e-02, -4.85931e-02, 1.65626e-01, -4.24748e-01, 3.92203e-01, -1.45061e-01),
    6: (-0.587543, -1.72115e-01, -1.2448e-01, 2.93709e-01, -3.88137e-01, 1.73249e-01, -1.15705e-03),
    7: (-1.0, -1.49285e-01, -7.86212e-02, 1.2925e-01, -6.37238e-02, 4.75671e-02, -1.02505e-02),
    8: (-1.0, -3.93985e-02, 5.60894e-02, -2.13772e-01, 3.01421e-01, -1.73006e-01, 3.56235e-02),
    9: (-4.61709, -7.47507e-02, 1.39587e-01, -1.29519e-01, 6.53366e-02, -1.7095e-02, 1.39077e-03),
    10: (1.22506, -1.9641e-02, -5.99107e-02, 3.35727e-02, -8.23674e-03, -1.8119e-03, 9.60538e-04),
    11: (-7.6337, -9.31878e-02, 3.17037e-02, -1.09974e-02, 2.09754e-03, -2.35096e-04, 2.01072e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8611023B2/embodiment-1")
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
