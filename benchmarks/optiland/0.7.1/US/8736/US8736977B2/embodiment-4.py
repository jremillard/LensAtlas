"""US8736977B2/embodiment-4: miniature camera lens, 5 elements, 3.79 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.049, None),  # 1: stop
    (1.83843, 0.674, (1.535, 56.3)),
    (21.8389, 0.429, None),
    (-3.1287, 0.247, (1.634, 23.8)),
    (-15.505, 0.101, None),  # 5
    (-39.096, 0.352, (1.544, 55.9)),
    (-6.9162, 0.379, None),
    (-3.3429, 0.61, (1.535, 56.3)),
    (-1.30068, 0.03, None),
    (3.1941, 0.897, (1.535, 56.3)),  # 10
    (1.05762, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.33, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.70729, 3.39652e-02, -1.72639e-02, 3.12824e-02, -4.97583e-02, 0.0, 0.0, 0.0),
    3: (-20.0, -3.13065e-02, -5.91119e-02, 1.78722e-02, -6.66785e-02, 0.0, 0.0, 0.0),
    4: (1.0, -6.54971e-02, -7.79963e-02, -5.27914e-02, 0.0, 0.0, 0.0, 0.0),
    5: (1.0, -1.86076e-02, 1.65278e-02, -2.93243e-02, 0.0, 0.0, 0.0, 0.0),
    6: (1.0, -7.90819e-02, 9.37294e-02, -3.15973e-02, -2.13321e-03, 0.0, 0.0, 0.0),
    7: (-20.0, -4.92684e-02, -1.47426e-02, -5.83342e-03, 1.8111e-02, 0.0, 0.0, 0.0),
    8: (0.942628, 2.10379e-01, -2.01826e-01, 1.22304e-01, -4.77339e-02, 7.93766e-03, 0.0, 0.0),
    9: (-3.7027, -6.84481e-03, 9.66812e-03, 7.12341e-03, -9.39572e-03, 7.74229e-03, -3.16065e-03, 4.464e-04),
    10: (-1.43721, -2.00296e-01, 6.2556e-02, -9.51973e-03, 2.07884e-03, -3.45621e-04, -2.4975e-05, 0.0),
    11: (-4.68454, -7.02224e-02, 2.33622e-02, -5.59632e-03, 6.98537e-04, -3.49079e-05, -4.66096e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736977B2/embodiment-4")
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
