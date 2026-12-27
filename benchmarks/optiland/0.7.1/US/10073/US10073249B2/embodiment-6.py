"""US10073249B2/embodiment-6: miniature camera lens, 6 elements, 4.32 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.32 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.756, 0.735, (1.544, 55.9)),  # 1
    (-3.482, 0.05, None),
    (2.268, 0.849, (1.544, 55.9)),
    (3.596, 0.15, None),
    (INF, 0.126, None),  # 5: stop
    (2.657, 0.341, (1.64, 23.3)),
    (2.711, 0.354, None),
    (14.568, 1.7, (1.544, 55.9)),
    (-1.796, 0.159, None),
    (-1.177, 0.663, (1.64, 23.3)),  # 10
    (-1.398, 0.101, None),
    (3.291, 0.764, (1.544, 55.9)),
    (1.367, 1.038, None),
    (INF, 0.26, (1.517, 64.2)),
    (INF, 0.52, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.435, 2.6014e-03, 1.5997e-04, 2.3393e-05, -1.6059e-06, 0.0, 0.0, 0.0),
    2: (-9.9373, 3.0207e-03, 7.5623e-04, -4.5192e-05, 1.4852e-05, 0.0, 0.0, 0.0),
    3: (-1.0439, -1.214e-02, 9.9966e-03, -4.28e-03, 2.2906e-03, -6.1767e-04, 1.1997e-04, 0.0),
    4: (2.4694, -5.0622e-02, 1.2232e-02, -2.2076e-03, -7.7304e-04, 8.5843e-04, -1.4849e-04, 0.0),
    6: (1.1034, -5.7027e-02, -1.2972e-02, -6.0495e-03, 3.9027e-03, -1.2903e-03, -1.3786e-04, 0.0),
    7: (-0.88783, -2.1576e-02, -1.5103e-02, 4.8299e-04, 1.9546e-03, -1.1333e-03, 1.5057e-04, 0.0),
    8: (19.184, 1.7779e-04, -5.0915e-04, 5.3045e-03, -1.9931e-03, -5.9223e-05, 1.3258e-04, -1.4315e-05),
    9: (-0.92266, 1.3146e-02, -3.0804e-03, 2.6091e-03, -1.405e-03, 1.0724e-04, 3.3346e-05, 0.0),
    10: (-2.562, 1.4105e-02, -1.6859e-03, 4.2203e-03, -3.729e-03, 1.053e-03, -1.5201e-04, 2.2596e-06),
    11: (-3.7351, -3.7962e-04, 1.6215e-02, -6.3814e-03, 1.6443e-03, -2.4268e-04, 1.4219e-05, 2.454e-08),
    12: (-0.52601, -9.3894e-02, 3.3553e-02, -1.0063e-02, 2.0568e-03, -2.4813e-04, 1.5958e-05, -4.2568e-07),
    13: (-5.7235, -3.241e-02, 9.8838e-03, -2.4047e-03, 3.7709e-04, -3.6813e-05, 2.0219e-06, -4.7089e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073249B2/embodiment-6")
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
