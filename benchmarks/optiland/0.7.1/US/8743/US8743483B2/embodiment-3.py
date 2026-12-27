"""US8743483B2/embodiment-3: miniature camera lens, 6 elements, 3.14 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.14 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.074, None),  # 1: stop
    (1.562, 0.2, (1.634, 23.8)),
    (1.298, 0.088, None),
    (1.77, 0.566, (1.544, 55.9)),
    (-6.269, 0.487, None),  # 5
    (-2.213, 0.303, (1.65, 21.4)),
    (-5.184, 0.118, None),
    (1.932, 0.332, (1.544, 55.9)),
    (2.572, 0.227, None),
    (-34.287, 0.463, (1.535, 56.3)),  # 10
    (-1.628, 0.202, None),
    (2.29, 0.424, (1.544, 55.9)),
    (0.804, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.165, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0475, -5.9921e-02, -3.6047e-02, -1.191e-02, -1.1242e-01, 1.1213e-01, 1.87e-02, 0.0),
    3: (-0.73825, -1.6109e-01, -4.4051e-02, 6.5536e-02, -2.4132e-01, 2.8414e-01, -1.1039e-01, 0.0),
    4: (-1.2964, -1.3602e-02, -1.2858e-02, -2.7485e-02, 2.4823e-02, -1.2108e-02, 0.0, 0.0),
    5: (9.9629, -7.5637e-02, -4.6253e-03, -7.9482e-02, 1.2865e-01, -6.5186e-02, 0.0, 0.0),
    6: (2.8707, -5.9103e-02, -1.847e-02, -1.536e-01, 6.4669e-01, -5.3786e-01, 1.4863e-01, 0.0),
    7: (-20.0, -7.7824e-02, -1.5808e-01, 2.4902e-01, -7.2128e-02, 1.2385e-02, -7.3239e-03, 0.0),
    8: (-0.85297, -3.0545e-02, -1.6486e-01, 1.2443e-01, -1.6402e-02, -1.7065e-02, 5.0503e-03, 0.0),
    9: (-7.966, 1.7727e-01, -3.5411e-01, 1.8471e-01, 3.9442e-03, -4.0608e-02, 1.4395e-02, -1.5434e-03),
    10: (-4.8721, 3.5949e-01, -3.5004e-01, 1.3009e-01, -1.4227e-02, -7.2892e-03, 2.8577e-03, -2.8268e-04),
    11: (-2.6694, 4.363e-01, -2.7586e-01, 7.8508e-02, -8.0705e-03, -1.0484e-03, 3.0977e-04, -1.8454e-05),
    12: (-3.3672, -2.1345e-01, 5.5319e-02, 1.922e-02, -1.4674e-02, 3.4448e-03, -3.529e-04, 1.2879e-05),
    13: (-3.5711, -1.5581e-01, 9.5017e-02, -4.0468e-02, 1.0954e-02, -1.8419e-03, 1.7465e-04, -7.0263e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-3")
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
