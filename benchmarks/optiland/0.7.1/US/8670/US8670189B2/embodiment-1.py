"""US8670189B2/embodiment-1: miniature camera lens, 4 elements, 3.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.03 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.82603, 0.367, (1.544, 55.9)),  # 1
    (-19.1374, 0.001, None),
    (INF, 0.618, None),  # 3: stop
    (-0.83852, 0.25, (1.634, 23.8)),
    (-1.67525, 0.07, None),  # 5
    (13.8313, 0.706, (1.544, 55.9)),
    (-1.04734, 0.07, None),
    (1.15431, 0.28, (1.544, 55.9)),
    (0.64453, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.742, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.18305, -3.02068e-02, -1.34662e-01, -1.08308e-01, -3.67931e-01, -8.74688e-02, 0.0, 0.0),
    2: (-1.0, -1.54181e-01, -1.35785e-01, -3.23707e-01, -1.60334e-01, 1.20473e+00, 0.0, 0.0),
    4: (-1.13759, -1.73285e-01, 1.33862e-01, 9.08255e-01, 1.01176e-01, -3.47783e+00, 2.5951e+00, 3.14651e+00),
    5: (0.494964, -1.573e-01, 3.84218e-01, 7.91611e-02, -1.366e-01, -8.72088e-02, 1.57481e-01, 2.86741e-02),
    6: (-50.0, 2.04472e-02, -1.26136e-02, 5.6351e-03, 4.57225e-03, 1.56416e-03, 8.15695e-04, -7.80344e-04),
    7: (-6.87621, -6.20813e-03, -1.60972e-02, -1.60143e-03, 5.66629e-03, 4.17549e-03, 1.4927e-03, -8.17716e-04),
    8: (-3.84277, -2.53831e-01, 3.44144e-02, 2.05944e-03, -7.11101e-03, -2.29459e-03, -8.48376e-04, 9.11767e-04),
    9: (-3.78969, -1.90994e-01, 5.53886e-02, -1.07855e-02, -2.25922e-03, 5.57507e-04, 1.875e-04, -6.26653e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8670189B2/embodiment-1")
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
