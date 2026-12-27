"""US8379324B2/table-19: miniature camera lens, 5 elements, 4.2 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.2 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.50574, 0.582, (1.544, 55.9)),
    (24.0964, 0.109, None),
    (-18.5323, 0.258, (1.634, 23.8)),
    (5.0026, 0.527, None),  # 5
    (-5.0663, 0.296, (1.634, 23.8)),
    (-43.4783, 0.294, None),
    (-168.8916, 0.878, (1.544, 55.9)),
    (-1.18925, 0.6, None),
    (-1.05897, 0.352, (1.544, 55.9)),  # 10
    (-11.4548, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.234, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.46936, 2.48853e-02, 4.08792e-02, -3.7901e-02, 4.11034e-02, 1.67658e-02, -2.82099e-02, 0.0),
    3: (-1.0, 1.69853e-02, -1.80144e-02, 8.85295e-02, -1.17837e-01, -6.44208e-02, 3.89946e-02, 0.0),
    4: (3.0, 7.74706e-03, 2.86908e-02, -7.51977e-02, 2.07031e-02, -1.19308e-01, 5.95103e-02, 0.0),
    5: (-1.0, 2.35454e-02, 1.16717e-02, 9.37992e-03, -6.69673e-02, -2.93589e-02, 9.29812e-02, 0.0),
    6: (-10.4289, -2.65798e-01, 3.40106e-02, -1.06362e-01, 3.444e-02, -4.71228e-04, 1.0803e-02, 0.0),
    7: (-1.0, -2.30672e-01, 8.97416e-02, -7.5848e-02, 5.60688e-02, -2.76063e-02, 1.76742e-02, 0.0),
    8: (-1.0, -9.92656e-02, 4.67196e-02, 1.34449e-02, -1.7106e-02, 6.39548e-03, -1.09595e-03, 0.0),
    9: (-0.774878, 5.1061e-02, -1.44127e-02, 3.48387e-02, -1.17268e-02, 1.10625e-03, -3.19965e-05, -1.09314e-06),
    10: (-1.62472, 1.17135e-01, -4.48627e-02, 7.79041e-03, -5.61845e-04, 6.85778e-05, -4.5859e-06, 6.45068e-07),
    11: (-1.0, 2.99395e-02, -1.6652e-02, 2.3089e-03, 1.00768e-06, -2.74264e-05, -2.08896e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8379324B2/table-19")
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
