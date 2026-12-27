"""US8325429B2/embodiment-5: miniature camera lens, 5 elements, 3.91 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.144, None),  # 1: stop
    (1.61336, 0.775, (1.544, 55.9)),
    (-15.7548, 0.05, None),
    (9.7248, 0.251, (1.634, 23.8)),
    (2.36802, 0.463, None),  # 5
    (12.4072, 0.265, (1.634, 23.8)),
    (7.3678, 0.217, None),
    (-4.1291, 0.943, (1.544, 55.9)),
    (-0.86241, 0.269, None),
    (-3.7297, 0.368, (1.544, 55.9)),  # 10
    (1.25413, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.387, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.98559, 2.00182e-01, -1.92603e-01, 1.56684e-01, -4.50091e-02, -5.93417e-02, -1.73795e-02),
    3: (-1.0, -6.34975e-02, 1.3528e-02, -1.71711e-01, 2.85303e-01, -3.51336e-01, 1.05986e-01),
    4: (10.0, -6.53333e-02, 2.46611e-02, 1.43004e-01, -6.32506e-01, 8.36609e-01, -4.62123e-01),
    5: (3.12806, -4.10735e-02, 5.65293e-02, 8.45788e-02, -3.25802e-01, 4.02487e-01, -1.81497e-01),
    6: (-1.0, -1.54043e-01, -1.29711e-01, 2.5386e-01, -2.23143e-01, 8.58048e-02, 0.0),
    7: (-1.0, -1.18735e-01, -8.84036e-02, 1.14246e-01, -4.87758e-02, 1.19387e-02, 0.0),
    8: (7.13435, -2.10786e-02, 6.56824e-02, -1.71177e-01, 1.98528e-01, -9.55876e-02, 1.70628e-02),
    9: (-3.51534, -1.17673e-01, 1.13641e-01, -8.84323e-02, 4.35725e-02, -9.71443e-03, 6.63722e-04),
    10: (-29.9889, -9.93844e-03, -2.26513e-02, 8.47034e-03, -5.43249e-04, -1.13709e-04, 1.29413e-05),
    11: (-9.93534, -4.34597e-02, 1.0593e-02, -4.19451e-03, 9.79058e-04, -1.26542e-04, 6.99146e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8325429B2/embodiment-5")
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
