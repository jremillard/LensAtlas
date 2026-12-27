"""US9435985B2/embodiment-5: wide-angle lens, 5 elements, 2.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.5 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.176, 0.32, (1.544, 55.9)),  # 1
    (4.474, 0.697, None),
    (INF, -0.003, None),  # 3: stop
    (6.253, 0.533, (1.544, 55.9)),
    (-1.535, 0.355, None),  # 5
    (-1.235, 0.25, (1.639, 23.5)),
    (-8.806, 0.052, None),
    (-6.465, 1.109, (1.544, 55.9)),
    (-0.761, 0.05, None),
    (2.036, 0.588, (1.544, 55.9)),  # 10
    (0.683, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.408, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (5.4434, 6.5914e-02, 1.8595e-03, -2.8179e-02, 4.1303e-02, -2.0429e-02, 2.0163e-04, 0.0),
    2: (-84.11, 2.206e-01, -1.1992e-01, -2.3857e-02, 3.0812e-01, -3.7592e-01, 1.2341e-01, 0.0),
    4: (-89.916, -2.0039e-01, 1.2025e+00, -1.8768e+01, 9.4315e+01, -1.852e+02, 0.0, 0.0),
    5: (2.6266, -2.1223e-01, -3.4746e-01, 7.4058e-01, -1.0545e+00, -8.4871e-01, 0.0, 0.0),
    6: (-2.3033, -6.1253e-01, -3.0202e-01, 1.8917e+00, -1.4221e+00, 1.3069e-01, 0.0, 0.0),
    7: (-68.953, -1.9511e-01, -2.5533e-01, 9.1083e-01, -8.3636e-01, 2.5291e-01, 0.0, 0.0),
    8: (24.232, 9.6896e-02, -5.2736e-01, 9.3599e-01, -9.0369e-01, 5.5958e-01, -2.3637e-01, 5.241e-02),
    9: (-2.0676, -9.6949e-02, 4.663e-02, -4.0235e-03, -3.7489e-02, 4.2391e-02, -1.0996e-02, 0.0),
    10: (-30.595, -1.3412e-02, -4.1871e-02, 3.0795e-02, -1.027e-02, 1.8866e-03, -1.8238e-04, 7.2234e-06),
    11: (-4.1511, -7.4148e-02, 3.1737e-02, -1.1249e-02, 2.6005e-03, -3.5321e-04, 2.4751e-05, -6.705e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-5")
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
