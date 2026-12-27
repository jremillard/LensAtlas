"""US8576503B2/embodiment-2: miniature camera lens, 4 elements, 3.06 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.06 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.31588, 0.488, (1.535, 56.3)),  # 1
    (7.4471, 0.048, None),
    (INF, 0.202, None),  # 3: stop
    (-11.8502, 0.446, (1.65, 21.4)),
    (6.9971, 0.319, None),  # 5
    (-1.24624, 0.412, (1.535, 56.3)),
    (-1.94439, 0.05, None),
    (1.03494, 0.914, (1.535, 56.3)),
    (1.34273, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.655534, 7.30994e-02, -1.06143e-01, 5.13352e-01, -6.54489e-01, -1.20291e-03),
    2: (-1.0, 2.81554e-02, -2.66434e-01, 4.4627e-01, -8.65305e-01, -1.66703e-06),
    4: (-244.32, -6.908e-02, -5.56765e-01, 1.1193e+00, -1.76086e+00, -1.69531e-06),
    5: (5.0, 1.55699e-01, -5.62083e-01, 9.05773e-01, -1.0043e+00, 4.16787e-01),
    6: (-20.0063, -7.36823e-02, -2.94532e-02, 4.92176e-02, -2.53719e-03, -1.14142e-01),
    7: (2.20896, -3.32411e-01, 4.77544e-01, -2.87099e-01, 1.18561e-01, 6.33689e-02),
    8: (-8.52872, -2.47385e-01, 1.45925e-01, -3.55169e-02, 3.13599e-03, 0.0),
    9: (-3.3259, -1.6613e-01, 7.89604e-02, -2.87426e-02, 5.74183e-03, -4.80494e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576503B2/embodiment-2")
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
