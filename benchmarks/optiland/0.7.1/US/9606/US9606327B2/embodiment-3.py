"""US9606327B2/embodiment-3: wide-angle lens, 6 elements, 1.55 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.55 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (-107.021, 0.238, (1.544, 55.9)),  # 1
    (1.209, 0.287, None),
    (INF, 0.006, None),  # 3: stop
    (2.425, 0.22, (1.639, 23.5)),
    (1.962, 0.05, None),  # 5
    (-15.68, 0.481, (1.544, 55.9)),
    (-0.861, 0.035, None),
    (1.997, 0.789, (1.544, 55.9)),
    (-0.908, 0.052, None),
    (-0.645, 0.268, (1.639, 23.5)),  # 10
    (-1.891, 0.317, None),
    (1.317, 0.368, (1.639, 23.5)),
    (0.973, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.293, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-50.0, 5.7783e-01, -1.1144e+00, 1.8973e+00, -1.7463e+00, 5.6591e-01, 7.6589e-02, 0.0),
    2: (-24.772, 2.6199e+00, -9.8086e+00, 3.353e+01, -2.3977e+01, -6.2273e+01, 0.0, 0.0),
    4: (-43.022, -6.0117e-01, -1.8266e+00, -2.0273e+00, -7.8015e+00, 0.0, 0.0, 0.0),
    5: (-42.722, 2.2233e-01, -5.0058e+00, 2.0124e+01, -5.0341e+01, 4.3927e+01, 0.0, 0.0),
    6: (-65.636, 3.5084e-01, 3.1549e-02, 3.8172e+00, -1.2742e+01, 1.2565e+01, 0.0, 0.0),
    7: (-1.8277, -5.1274e-01, 2.7517e+00, -1.4107e+01, 4.0183e+01, -3.4622e+01, 0.0, 0.0),
    8: (-30.993, 3.3391e-01, -5.7815e-01, 6.7678e-01, -1.209e-01, -1.9575e-01, 0.0, 0.0),
    9: (-0.13475, 1.9183e+00, -6.7169e+00, 1.1961e+01, -1.0209e+01, 3.801e+00, 0.0, 0.0),
    10: (-6.4865, 1.3786e+00, -4.3432e+00, 4.5193e+00, 5.6027e-01, -4.7488e+00, 2.7586e+00, 0.0),
    11: (-65.987, 6.2922e-01, -2.0853e-01, -1.2896e+00, 2.2436e+00, -1.5595e+00, 4.1908e-01, 0.0),
    12: (-1.1488, -5.7596e-01, 3.9882e-01, -4.8294e-01, 5.6436e-01, -3.1479e-01, 7.7413e-03, 3.7519e-02),
    13: (-4.6286, -1.4289e-01, -1.1526e-01, 2.8707e-01, -2.8855e-01, 1.5861e-01, -4.7377e-02, 5.9462e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606327B2/embodiment-3")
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
