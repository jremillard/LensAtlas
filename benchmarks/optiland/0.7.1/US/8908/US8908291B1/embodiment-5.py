"""US8908291B1/embodiment-5: miniature camera lens, 4 elements, 2.29 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.29 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (1.3, 0.46, (1.515, 56)),
    (60.0, 0.26, None),
    (-3.58, 0.25, (1.642, 22)),
    (7.77, 0.08, None),  # 5
    (-5.19, 0.72, (1.544, 56)),
    (-0.57, 0.2, None),
    (-24.57, 0.25, (1.515, 57)),
    (0.67, 0.27, None),
    (INF, 0.21, (1.517, 64)),  # 10
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.52568, 3.38e-01, -9.228e-01, 1.7896e+00, -3.0481e+00, -7.6957e+00, 1.49845e+01),
    3: (99.0, -3.42e-01, -3.468e-01, -3.6859e+00, 2.8536e+01, -1.166518e+02, 1.662789e+02),
    4: (10.68248, -9.005e-01, 6.795e-01, -6.2439e+00, 1.84839e+01, -2.47615e+01, 3.34983e+01),
    5: (77.39232, -6.998e-01, 1.1302e+00, -9.404e-01, 1.614e-01, 1.0407e+00, -5.358e-01),
    6: (37.9639, -3.132e-01, 1.0288e+00, 8.39e-02, -2.7897e+00, 3.3859e+00, -1.1955e+00),
    7: (-2.8507, -3.105e-01, 2.88e-01, -2.456e-01, 6.18e-01, -3.46e-01, -2.21e-02),
    8: (-6.3455, -1.112e-01, -2.66e-02, 7.4e-03, 2.6e-02, -8.8e-03, 1e-04),
    9: (-5.646, -1.62e-01, 1.046e-01, -6.49e-02, 2.28e-02, -4.1e-03, 3e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8908291B1/embodiment-5")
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
