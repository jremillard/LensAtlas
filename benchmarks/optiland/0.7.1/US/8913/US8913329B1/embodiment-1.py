"""US8913329B1/embodiment-1: miniature camera lens, 5 elements, 2.85 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.85 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.419, 0.508, (1.565, 54.5)),  # 1
    (5.82, 0.12, None),
    (INF, 0.131, None),  # 3: stop
    (-5.338, 0.303, (1.565, 54.5)),
    (-4.513, 0.195, None),  # 5
    (47.819, 0.249, (1.64, 23.3)),
    (5.861, 0.166, None),
    (-1.568, 0.61, (1.544, 55.9)),
    (-0.628, 0.289, None),
    (-17.129, 0.281, (1.535, 55.7)),  # 10
    (0.893, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.27, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-11.21, 4.5726e-01, -7.7316e-01, 1.1074e+00, -8.834e-01, 9.4538e-02, 1.5705e-01, 0.0),
    2: (12.621, -4.9879e-02, 6.7068e-02, -6.8397e-01, 1.8059e+00, -2.4211e+00, 1.4344e+00, 0.0),
    4: (15.262, -1.0294e-01, 1.7431e-02, 2.7726e-01, -2.2978e+00, 6.3321e+00, -6.1825e+00, 0.0),
    5: (15.063, -3.4455e-01, 1.6004e-01, 4.8691e-01, -3.0677e+00, 6.8271e+00, -5.0912e+00, 0.0),
    6: (20.0, -1.048e+00, 1.4332e+00, -8.795e+00, 2.0366e+01, -1.5113e+01, 0.0, 0.0),
    7: (9.857, -4.2255e-01, -9.3864e-01, 5.9641e+00, -1.8829e+01, 3.1819e+01, -2.6485e+01, 8.3698e+00),
    8: (-30.0, -6.4997e-01, 1.5618e+00, -2.261e+00, 1.148e+00, 1.0464e+00, -1.0879e+00, 0.0),
    9: (-3.3273, -6.0498e-01, 9.7691e-01, -1.5967e+00, 1.9445e+00, -1.078e+00, 2.1093e-01, 0.0),
    10: (20.0, -2.6656e-01, 2.297e-01, -1.7223e-01, 8.4225e-02, -1.9835e-02, 1.7243e-03, 0.0),
    11: (-7.7132, -2.2124e-01, 1.9114e-01, -1.2808e-01, 5.0118e-02, -1.0472e-02, 8.947e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8913329B1/embodiment-1")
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
