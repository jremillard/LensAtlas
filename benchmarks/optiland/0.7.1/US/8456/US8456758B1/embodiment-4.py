"""US8456758B1/embodiment-4: miniature camera lens, 5 elements, 3.89 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.89 / 2.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.46155, 0.541, (1.544, 55.9)),  # 1
    (3.608, 0.079, None),
    (INF, 0.02, None),  # 3: stop
    (8.9056, 0.314, (1.634, 23.8)),
    (2.79889, 0.195, None),  # 5
    (4.7135, 0.492, (1.544, 55.9)),
    (-3.6632, 0.624, None),
    (-1.10483, 0.36, (1.634, 23.8)),
    (-1.3475, 0.123, None),
    (2.08008, 0.7, (1.544, 55.9)),  # 10
    (1.27111, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.214944, -1.41695e-02, 5.94592e-02, -2.06559e-01, 2.65459e-01, -1.73009e-01, -3.62292e-03, 0.0),
    2: (14.3813, -1.97189e-01, 9.98624e-02, -9.66015e-02, -1.1292e-01, -3.51899e-02, 6.93643e-03, 0.0),
    4: (-84.4882, -2.37809e-01, 4.75319e-01, -3.85618e-01, 5.91359e-02, 1.70813e-02, -7.61153e-03, 0.0),
    5: (-12.0099, -1.24569e-01, 4.07448e-01, -1.8382e-01, 1.41802e-02, 1.5453e-02, -4.03665e-02, 0.0),
    6: (-20.3037, -1.31422e-01, 7.81618e-03, 1.55346e-01, 1.91765e-02, -2.79591e-01, 3.41477e-01, -1.62513e-01),
    7: (-17.8786, -9.34072e-02, -8.80933e-02, 1.39578e-01, -1.20164e-02, -2.13617e-02, -2.56032e-03, 0.0),
    8: (-3.46677, 4.72951e-02, -4.34127e-01, 4.51366e-01, -1.47457e-01, 1.4769e-02, -1.38318e-02, -2.96287e-03),
    9: (-0.352703, 1.27249e-01, -1.38734e-01, 3.73655e-02, 5.56825e-02, -9.97086e-03, -2.06141e-02, 6.87663e-03),
    10: (-15.6169, -1.66653e-01, 5.05339e-02, -1.18038e-02, 1.93497e-03, 5.48904e-04, -1.83349e-04, 8.45456e-06),
    11: (-6.29881, -7.49457e-02, 2.75418e-02, -8.23131e-03, 1.57091e-03, -1.73186e-04, 9.19346e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456758B1/embodiment-4")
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
