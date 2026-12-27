"""US8675289B2/embodiment-8: miniature camera lens, 5 elements, 2.93 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.93 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.136, None),  # 1: stop
    (1.33086, 0.358, (1.542, 62.9)),
    (3.6681, 0.184, None),
    (3.3819, 0.255, (1.64, 23.3)),
    (1.95835, 0.139, None),  # 5
    (-46.5116, 0.489, (1.544, 55.9)),
    (-1.35384, 0.339, None),
    (-0.55178, 0.255, (1.64, 23.3)),
    (-0.85654, 0.048, None),
    (1.33531, 0.83, (1.544, 55.9)),  # 10
    (1.22394, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.118886, -4.51561e-03, 1.2496e-01, -4.10745e-01, 8.1955e-01, -1.10184e+00, 8.55184e-02, 0.0),
    3: (5.17076, -1.95137e-01, 1.31765e-01, -3.28163e-01, -4.34715e-01, 2.45857e-02, -1.22676e-01, 0.0),
    4: (-7.79668, -5.56153e-01, 4.54261e-01, -1.43092e+00, 7.83324e-01, -4.66058e-02, 7.84948e-02, 0.0),
    5: (-13.611, -2.98673e-01, 2.75708e-01, -6.23782e-01, 3.09414e-01, -3.73841e-02, 1.5283e-02, 0.0),
    6: (-1.0, -2.0419e-01, -1.10698e-02, 6.2358e-01, -2.55028e-01, -1.70491e+00, 2.94968e+00, -1.818e+00),
    7: (1.08617, -2.00674e-02, -2.90825e-02, 1.18238e-01, 7.30965e-01, -4.52101e-01, -2.83937e-05, 0.0),
    8: (-3.02616, -8.84415e-02, -7.59129e-01, 1.50195e+00, -1.17097e+00, 8.81111e-02, 4.02431e-01, -4.23905e-01),
    9: (-0.659819, 3.61702e-01, -3.73477e-01, 1.28976e-01, 2.24378e-01, -1.10867e-01, -1.48607e-01, 1.15479e-01),
    10: (-16.3395, -2.34644e-01, 9.9519e-02, -4.99189e-02, 1.23836e-02, 5.54177e-03, -5.10504e-04, -5.8923e-04),
    11: (-7.0673, -9.43344e-02, 4.07924e-02, -1.84785e-02, 5.4333e-03, -9.89588e-04, 9.09876e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-8")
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
