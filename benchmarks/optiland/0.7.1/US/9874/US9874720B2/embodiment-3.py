"""US9874720B2/embodiment-3: miniature camera lens, 5 elements, 3.88 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.275, None),  # 1: stop
    (1.681, 0.766, (1.544, 55.9)),
    (-24.398, 0.085, None),
    (12.507, 0.24, (1.64, 23.3)),
    (2.474, 0.492, None),  # 5
    (13.266, 0.34, (1.554, 41.1)),
    (-26.498, 0.485, None),
    (3.385, 0.3, (1.53, 56)),
    (100.0, 0.442, None),
    (2.392, 0.45, (1.544, 55.9)),  # 10
    (0.914, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.31504, -2.184e-02, 4.162e-02, -1.2173e-01, 1.2637e-01, -5.4821e-02, 0.0, 0.0),
    3: (-90.0, -2.555e-02, 1.4387e-01, -3.9128e-01, 4.4331e-01, -1.8355e-01, 0.0, 0.0),
    4: (-90.0, -6.5043e-02, 2.192e-01, -4.5499e-01, 4.973e-01, -1.9159e-01, 0.0, 0.0),
    5: (-23.442, 1.1877e-01, -5.6213e-02, 1.973e-03, 6.0775e-02, -1.3858e-02, 0.0, 0.0),
    6: (25.892, -9.6721e-02, -2.5499e-01, 7.8349e-01, -1.205e+00, 9.3455e-01, -2.9675e-01, 2.1621e-02),
    7: (89.907, -1.2255e-01, -1.459e-01, 1.8144e-01, 1.2357e-01, -4.4768e-01, 3.6866e-01, -9.576e-02),
    8: (0.70929, 1.6038e-01, -2.5373e-01, 2.0345e-01, -1.3552e-01, 4.3918e-02, -5.0155e-03, 0.0),
    9: (65.412, 1.2485e-01, 1.5214e-02, -1.1281e-01, 5.8076e-02, -1.167e-02, 8.4596e-04, 0.0),
    10: (-90.0, -4.4319e-01, 3.311e-01, -1.3212e-01, 3.3089e-02, -5.1641e-03, 4.5828e-04, -1.7642e-05),
    11: (-9.7455, -1.6104e-01, 6.9374e-02, -1.6428e-02, 1.5595e-03, -2.2552e-05, 5.7368e-06, -1.0894e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874720B2/embodiment-3")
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
