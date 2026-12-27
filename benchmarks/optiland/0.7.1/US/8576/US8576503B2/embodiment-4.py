"""US8576503B2/embodiment-4: miniature camera lens, 4 elements, 3.47 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.47 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.04908, 0.482, (1.544, 55.9)),
    (30.8356, 0.07, None),
    (-29.0539, 0.26, (1.632, 23.4)),
    (3.0218, 0.529, None),  # 5
    (-2.32845, 0.729, (1.544, 55.9)),
    (-4.7105, 0.137, None),
    (1.38957, 0.493, (1.544, 55.9)),
    (1.15007, 0.45, None),
    (INF, 0.4, (1.517, 64.2)),  # 10
    (INF, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.612604, 5.21816e-02, 7.59986e-02, -6.94473e-01, 1.96333e+00, -2.37642e+00, -1.98236e+00, 0.0),
    3: (-1.0, -1.25487e-01, -9.63337e-02, -5.77796e-01, 2.03706e+00, -4.59311e+00, 3.01863e-05, 0.0),
    4: (-1.0, -1.77062e-02, 6.82382e-02, -2.00816e-01, 3.57463e-01, 1.11557e+00, -5.32128e+00, 0.0),
    5: (10.1208, 1.54736e-01, 2.38064e-01, 1.36516e-01, 5.94549e-01, 8.80708e-01, 3.01598e-05, 0.0),
    6: (-9.96092, -2.15987e-01, -1.11782e-01, -9.12295e-01, 3.02964e+00, -3.23305e+00, -1.64877e+00, 3.86723e+00),
    7: (8.56904, -5.89115e-01, 8.1565e-01, -8.21883e-01, 3.95292e-01, 1.33161e-01, -1.78524e-01, 3.98864e-02),
    8: (-9.15983, -6.06262e-01, 3.16725e-01, -4.18996e-02, -5.35131e-03, -2.89722e-04, 1.01988e-03, -2.50793e-04),
    9: (-5.51164, -2.59364e-01, 1.37765e-01, -5.58302e-02, 1.12579e-02, 3.18566e-05, -5.85614e-04, 9.42212e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-4")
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
