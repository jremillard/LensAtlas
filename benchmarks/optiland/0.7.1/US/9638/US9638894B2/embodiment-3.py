"""US9638894B2/embodiment-3: miniature camera lens, 5 elements, 3.94 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 2.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.298, None),  # 1: stop
    (1.556, 0.634, (1.53, 55.8)),
    (29.282, 0.035, None),
    (13.172, 0.22, (1.632, 23.4)),
    (2.92, 0.35, None),  # 5
    (12.918, 0.335, (1.544, 55.9)),
    (-24.774, 0.678, None),
    (46.263, 0.68, (1.632, 23.4)),
    (7.68, 0.063, None),
    (1.626, 0.765, (1.544, 55.9)),  # 10
    (1.36, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.241, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.094846, 2.7862e-03, 9.6927e-04, 4.2508e-02, -9.7624e-02, 3.3297e-02, 9.137e-02, -8.4032e-02),
    3: (-90.0, -1.1851e-01, 4.6889e-01, -8.6302e-01, 8.0522e-01, -4.7369e-01, 5.925e-02, 4.7943e-02),
    4: (-90.0, -1.5803e-01, 6.3554e-01, -1.163e+00, 1.1912e+00, -7.5007e-01, 1.3982e-01, 7.0116e-02),
    5: (-34.811, 1.1299e-01, -4.9741e-02, 2.3297e-01, -5.5363e-01, 6.7976e-01, -4.165e-01, 1.2116e-01),
    6: (-40.02, -1.459e-01, 8.708e-02, -1.8366e-01, 2.3011e-01, -1.8752e-01, 5.8603e-02, 2.4045e-02),
    7: (-1.0, -9.9913e-02, -5.8122e-02, 1.5006e-01, -2.7005e-01, 3.0752e-01, -1.9958e-01, 6.3465e-02),
    8: (-68.947, 9.3703e-02, -1.7987e-01, 1.5739e-01, -1.2764e-01, 7.1398e-02, -2.4103e-02, 3.4511e-03),
    9: (-1.0, -1.7529e-02, -3.3935e-04, -7.3185e-03, 3.6326e-03, -9.5196e-04, 1.5067e-04, -1.0272e-05),
    10: (-3.1045, -2.4042e-01, 1.0357e-01, -2.7466e-02, 4.9401e-03, -5.6553e-04, 3.6521e-05, -1.0055e-06),
    11: (-1.129, -2.2519e-01, 9.9472e-02, -3.3735e-02, 7.553e-03, -1.0179e-03, 7.343e-05, -2.1557e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638894B2/embodiment-3")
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
