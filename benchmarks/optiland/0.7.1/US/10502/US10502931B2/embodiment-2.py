"""US10502931B2/embodiment-2: miniature camera lens, 7 elements, 3.66 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.66 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.437, 0.186, (1.584, 28.2)),  # 1
    (11.79, 0.218, None),
    (3.027, 0.3, (1.584, 28.2)),
    (2.827, 0.168, None),
    (INF, 0.068, None),  # 5: stop
    (2.405, 0.616, (1.544, 55.9)),
    (-3.373, 0.078, None),
    (-14.31, 0.339, (1.639, 23.5)),
    (3.13, 0.363, None),
    (-156.68, 0.386, (1.66, 20.3)),  # 10
    (-319.016, 0.312, None),
    (-7.608, 0.801, (1.544, 55.9)),
    (-0.929, 0.05, None),
    (2.962, 0.497, (1.559, 40.4)),
    (0.746, 0.6, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.638, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-11.301, -1.2625e-03, -1.3257e-03, -1.7075e-03, -3.8281e-05, 0.0, 0.0),
    2: (-74.419, 3.1869e-03, -5.8329e-03, -1.021e-03, 1.3607e-04, 0.0, 0.0),
    3: (-1.3444, -4.7749e-02, -2.8586e-03, -7.6619e-03, 9.3912e-03, 0.0, 0.0),
    4: (-1.3416, -9.27e-02, -1.4777e-02, 1.0399e-02, 1.0911e-02, 0.0, 0.0),
    6: (-8.3459, 1.4634e-02, -7.2348e-02, -2.4538e-02, 1.9141e-02, 0.0, 0.0),
    7: (-47.446, -6.2065e-03, -2.1071e-01, 1.691e-01, -5.162e-02, 0.0, 0.0),
    8: (87.172, 1.2958e-01, -4.0875e-01, 4.6213e-01, -2.2474e-01, 4.0713e-02, 0.0),
    9: (3.9644, -2.3273e-02, -1.0367e-01, 1.0652e-01, -6.3593e-02, 1.1091e-02, 0.0),
    10: (-90.0, -4.4183e-02, -2.5946e-02, -6.254e-03, 1.3063e-02, -3.2707e-03, 0.0),
    11: (-45.886, -6.6152e-02, 2.9756e-02, -1.806e-02, -1.3925e-02, 2.1096e-02, -5.3817e-03),
    12: (14.223, -1.9992e-02, 2.1452e-02, -1.49e-02, 1.1667e-02, -3.0262e-03, 1.0081e-04),
    13: (-5.4978, -1.8609e-01, 2.1418e-01, -1.7479e-01, 9.2782e-02, -2.4229e-02, 2.3682e-03),
    14: (-0.17165, -1.7866e-01, 7.4889e-02, -2.3938e-02, 5.5022e-03, -7.2715e-04, 3.9002e-05),
    15: (-4.3428, -6.9293e-02, 2.3382e-02, -5.5974e-03, 7.3493e-04, -4.5609e-05, 8.0073e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502931B2/embodiment-2")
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
