"""US8358473B2/table-22: miniature camera lens, 4 elements, 3.42 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.42 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.3579, 0.542, (1.544, 55.9)),  # 1
    (22.8913, 0.042, None),
    (INF, 0.016, None),  # 3: stop
    (2.47949, 0.231, (1.65, 21.4)),
    (1.20574, 0.545, None),  # 5
    (-2.76161, 0.546, (1.544, 55.9)),
    (-2.22742, 0.542, None),
    (1.13475, 0.6, (1.535, 56.3)),
    (1.06066, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.228, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0296124, 2.77385e-02, 5.02042e-02, -2.93692e-02, 1.01766e-01, 0.0, 0.0),
    2: (-90.0, 5.31752e-02, 1.03699e-01, -1.92632e-01, 6.1267e-02, 0.0, 0.0),
    4: (-31.853, 7.67451e-02, -3.0196e-01, 4.30269e-01, -7.56449e-01, 0.0, 0.0),
    5: (1.18475, -2.87424e-01, 2.32969e-01, -6.88366e-01, 4.39077e-01, -3.90517e-01, 0.0),
    6: (-2.21556, -2.26762e-01, 1.59884e-01, -3.38367e-01, 3.13744e-01, 9.06079e-02, 0.0),
    7: (-0.025147, -4.06988e-01, 4.55409e-01, -4.62874e-01, 1.90065e-01, 0.0, 0.0),
    8: (-3.49405, -2.47203e-01, 1.05586e-01, -2.10892e-02, 4.64582e-04, 6.98447e-04, -9.27712e-05),
    9: (-3.25124, -1.65013e-01, 7.15536e-02, -2.58394e-02, 6.2692e-03, -9.89401e-04, 8.08507e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-22")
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
