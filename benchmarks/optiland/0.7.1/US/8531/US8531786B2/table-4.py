"""US8531786B2/table-4: miniature camera lens, 5 elements, 3.29 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.29 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.036, None),  # 1: stop
    (2.60497, 0.735, (1.544, 55.9)),
    (-1.98338, 0.15, None),
    (-12.0973, 0.245, (1.634, 23.8)),
    (2.69784, 0.397, None),  # 5
    (-9.5183, 0.389, (1.634, 23.8)),
    (-28.9352, 0.119, None),
    (-3.5561, 0.685, (1.544, 55.9)),
    (-0.74307, 0.231, None),
    (-61.6143, 0.347, (1.53, 55.8)),  # 10
    (0.82063, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.237, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-25.1219, 1.03528e-01, -3.21309e-01, 2.89546e-01, -3.28673e-01, 4.67871e-02, -2.44535e-02),
    3: (-6.18551, -1.21947e-01, -1.02647e-01, 5.89428e-02, 1.71423e-02, -8.08678e-02, 9.99005e-03),
    4: (3.0, -6.42311e-02, -1.30442e-01, 4.23469e-01, -7.21205e-01, 8.2678e-01, -3.883e-01),
    5: (-11.3175, -6.06786e-02, -6.52542e-02, 1.53736e-01, -3.94231e-01, 3.72224e-01, -1.46766e-01),
    6: (3.0, -1.84648e-01, -1.31409e-01, 2.75344e-01, -3.66226e-01, 1.69011e-01, -1.3302e-11),
    7: (-1.0, -1.11992e-01, -9.37303e-02, 1.25484e-01, -6.61474e-02, 4.5706e-02, -9.90717e-03),
    8: (6.08615, 3.79604e-02, 7.41536e-02, -2.14415e-01, 2.99317e-01, -1.73542e-01, 3.74546e-02),
    9: (-3.36558, -1.23868e-01, 1.71181e-01, -1.21236e-01, 6.68802e-02, -1.67334e-02, 1.06166e-03),
    10: (-1.0, -3.87886e-02, -6.03147e-02, 3.9588e-02, -6.72586e-03, -2.18669e-03, 7.09323e-04),
    11: (-5.91779, -9.36696e-02, 3.14019e-02, -1.09469e-02, 2.18529e-03, -2.87776e-04, 1.5459e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8531786B2/table-4")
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
