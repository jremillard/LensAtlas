"""US9733456B1/embodiment-4: miniature camera lens, 6 elements, 6.243 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.243 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (6.763617137, 0.736, (1.545, 55.96)),
    (25.5338036, 0.0, None),
    (INF, 0.701, None),
    (13.70697121, 0.38, (1.642, 22.46)),  # 5
    (7.713721881, 0.135, None),
    (25.54464734, 0.805, (1.545, 55.96)),
    (9.342446412, 0.155, None),
    (5.322460015, 0.975, (1.545, 55.96)),
    (-86.38974151, 0.821, None),  # 10
    (-4.524169681, 1.6, (1.545, 55.96)),
    (-1.603340596, 0.1, None),
    (3.318141724, 0.919, (1.642, 22.46)),
    (1.378825348, 1.628, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-9.999741, 7.674759e-03, -1.309584e-02, 1.290526e-02, -7.888437e-03, 2.706195e-03, -4.867807e-04, 3.449133e-05, 1.181645e-09),
    3: (0.0, -7.22318e-03, -6.566399e-04, -5.264476e-04, 3.256591e-04, -1.782763e-04, 4.573683e-05, -5.080205e-06, 0.0),
    5: (0.0, -7.494085e-03, -1.293301e-02, 7.028622e-03, -2.077854e-03, 2.458217e-04, 6.457029e-06, -3.091317e-06, 0.0),
    6: (-12.04661, 1.077079e-02, -1.537839e-02, 6.586415e-03, -1.657777e-03, 2.43744e-04, -1.974956e-05, 6.789575e-07, 0.0),
    7: (0.0, 8.753386e-03, -2.571249e-03, -5.537406e-04, 4.255619e-04, -9.760824e-05, 9.521003e-06, -3.290196e-07, 0.0),
    8: (0.0, -2.084845e-02, 2.813864e-03, 2.29455e-04, -3.170799e-04, 7.276643e-05, -7.411126e-06, 2.915901e-07, 0.0),
    9: (-0.04908141, -1.757277e-02, 1.96138e-03, -4.180669e-04, 5.752974e-05, -9.582305e-06, 1.049362e-06, -3.980221e-08, 0.0),
    10: (0.0, -7.398413e-03, 2.863219e-03, -1.135573e-03, 2.142663e-04, -2.521035e-05, 1.671769e-06, -4.438308e-08, 0.0),
    11: (0.5891255, -1.886853e-02, 4.556595e-03, -4.193481e-05, -1.828872e-04, 3.486655e-05, -2.533107e-06, 6.630714e-08, 0.0),
    12: (-1.375853, 1.953508e-02, -9.002031e-03, 2.287401e-03, -3.683138e-04, 3.538786e-05, -1.774869e-06, 3.558874e-08, 0.0),
    13: (-19.91639, 1.122155e-02, -2.424753e-03, 2.606721e-04, -2.040563e-05, 1.034274e-06, -2.914787e-08, 3.390579e-10, 0.0),
    14: (-4.29796, 1.60023e-03, -4.755922e-04, 3.003917e-05, -1.021916e-06, 2.004386e-08, -2.289574e-10, 1.247244e-12, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733456B1/embodiment-4")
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
