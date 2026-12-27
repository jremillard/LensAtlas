"""US8441744B2/embodiment-2: miniature camera lens, 4 elements, 4.04 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.04 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.83973, 0.729, (1.544, 55.9)),
    (25.9271, 0.072, None),
    (-11.9903, 0.3, (1.544, 55.9)),
    (-3.6774, 0.48, None),  # 5
    (-0.88637, 0.481, (1.632, 23.4)),
    (-1.66984, 0.238, None),
    (2.11091, 1.287, (1.544, 55.9)),
    (2.77553, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.40603, -2.21683e-02, -3.33997e-02, 1.29747e-01, -4.33012e-01, 1.95142e-01, 1.43656e-01, -3.27123e-01),
    3: (-1.0, -4.60563e-01, -5.48635e-02, 5.26833e-01, -3.28534e-01, -1.98363e-01, -9.44624e-02, 1.96836e-01),
    4: (-1.0, -5.10091e-01, 1.33065e-01, 6.24645e-01, -2.98719e-01, -1.80202e-01, -5.28628e-01, 5.97867e-01),
    5: (9.78068, -1.00923e-01, 1.12764e-01, 1.45161e-01, -3.7837e-01, 4.08465e-01, 1.55717e-02, -2.09382e-01),
    6: (-4.87651, -5.83504e-01, 6.21168e-01, -5.37298e-01, 3.21303e-01, 1.30534e-01, 1.71722e-01, -3.40271e-01),
    7: (-0.392866, -1.29127e-01, 1.58917e-01, -1.1061e-01, 1.30544e-01, -2.3729e-03, -4.16965e-02, 1.19048e-02),
    8: (-15.9594, -1.24251e-01, 4.14966e-02, -1.08542e-02, 1.57951e-03, 3.00008e-04, -9.97356e-05, 6.35721e-06),
    9: (-1.59053, -8.55988e-02, 2.02452e-02, -4.10423e-03, 4.13079e-04, -1.05699e-05, -3.83272e-07, -1.92842e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441744B2/embodiment-2")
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
