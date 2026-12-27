"""US11079570B2/embodiment-4: miniature camera lens, 4 elements, 3.58 mm, f/1.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 20000.0
STOP = 3
EPD = 3.58 / 1.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.275, 0.313, (1.633, 19.4)),  # 1
    (0.892, 0.315, None),
    (INF, -0.041, None),  # 3: stop
    (1.406, 1.211, (1.61, 23.5)),
    (-18.061, 0.306, None),  # 5
    (INF, 0.528, None),
    (-1.028, 0.422, (1.633, 19.4)),
    (-0.842, 0.03, None),
    (1.588, 0.286, (1.633, 19.4)),
    (0.902, 0.7, None),  # 10
    (INF, 0.21, (1.504, 64.2)),
    (INF, 0.621, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.4548, 9.6083e-02, -1.6667e-01, 1.2257e-01, -5.5111e-02, 1.2588e-02, -1.0993e-03, 0.0),
    2: (-2.1238, -1.2888e-01, 8.5108e-02, -8.3258e-02, 3.9883e-02, -9.2674e-03, 8.8252e-04, 0.0),
    4: (-0.51219, -9.6801e-02, 5.4024e-02, -5.295e-02, 2.174e-02, -4.2976e-03, 3.0401e-04, 0.0),
    5: (-90.0, -1.8718e-02, 1.3301e-02, -1.8825e-02, 7.7786e-03, -1.3706e-03, 8.0124e-05, 0.0),
    7: (-3.165, -3.1484e-02, -5.9992e-02, 1.7705e-01, -1.3648e-01, 5.2852e-02, -1.0392e-02, 8.542e-04),
    8: (-3.5046, 1.8164e-01, -7.5467e-01, 1.4506e+00, -1.535e+00, 9.6746e-01, -3.356e-01, 4.9445e-02),
    9: (-4.8296, 7.5945e-02, -3.2362e-01, 3.865e-01, -2.8285e-01, 1.0092e-01, -9.4699e-03, -2.4286e-03),
    10: (-13.25, 3.2539e-01, -9.1368e-01, 1.3004e+00, -1.1748e+00, 6.3462e-01, -1.8669e-01, 2.2894e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11079570B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
