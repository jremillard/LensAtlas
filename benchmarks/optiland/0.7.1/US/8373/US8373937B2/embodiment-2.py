"""US8373937B2/embodiment-2: miniature camera lens, 2 elements, 1.96 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.96 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.127, None),  # 1: stop
    (0.51129, 0.344, (1.544, 55.9)),
    (1.06601, 0.332, None),
    (-1.18992, 0.673, (1.634, 23.8)),
    (-1.96262, 0.3, None),  # 5
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0102842, -4.95418e-02, 4.14473e+00, -9.25889e+00, -2.16113e+02, 2.63336e+03, -7.05992e+03, 1.72901e+03),
    3: (8.54454, 4.80407e-01, -1.38709e+01, 1.62786e+02, -1.96302e+02, -9.37811e+03, 4.97092e+04, -4.01151e+03),
    4: (10.0, 2.00069e-01, -3.08483e+01, 3.24484e+02, -9.13241e+02, -1.00177e+04, 5.16904e+04, -4.69971e+04),
    5: (0.0667736, -4.87595e-01, 5.12086e+00, -4.54919e+01, 1.94474e+02, -4.49499e+02, 5.33268e+02, -2.57215e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8373937B2/embodiment-2")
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
