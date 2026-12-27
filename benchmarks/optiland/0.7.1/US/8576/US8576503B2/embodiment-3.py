"""US8576503B2/embodiment-3: miniature camera lens, 4 elements, 3.32 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.32 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.22411, 0.499, (1.535, 56.3)),  # 1
    (7.4471, 0.041, None),
    (INF, 0.251, None),  # 3: stop
    (-8.5942, 0.292, (1.634, 23.8)),
    (5.4326, 0.337, None),  # 5
    (-1.30178, 0.34, (1.634, 23.8)),
    (-2.29555, 0.075, None),
    (1.01529, 0.747, (1.535, 56.3)),
    (1.57535, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.63, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.716264, 7.28466e-02, -1.55769e-01, 6.2172e-01, -8.63411e-01, -1.19681e-03),
    2: (-1.0, -3.36086e-02, -5.08219e-02, -5.13164e-01, 4.44357e-01, -9.86714e-07),
    4: (-109.884, -7.32347e-02, -7.50199e-01, 1.33756e+00, -1.05866e+00, -1.01429e-06),
    5: (5.0, 1.63256e-01, -6.47555e-01, 8.814e-01, -6.00338e-01, 4.16787e-01),
    6: (-18.9192, -2.47703e-02, -2.92997e-02, 2.01168e-02, -2.25189e-01, -1.14142e-01),
    7: (2.8167, -2.05671e-01, 4.70564e-01, -3.2291e-01, 8.04884e-02, 2.37546e-02),
    8: (-8.84601, -2.38339e-01, 1.44734e-01, -3.6611e-02, 3.49936e-03, 0.0),
    9: (-4.62311, -1.82868e-01, 8.21792e-02, -2.9557e-02, 5.84724e-03, -4.64142e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-3")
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
