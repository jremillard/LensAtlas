"""US10670833B2/embodiment-6: wide-angle lens, 6 elements, 2.75 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.75 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.194, 3.192, (1.729, 54.7)),  # 1
    (2.961, 2.473, None),
    (-94.426, 4.444, (1.834, 37.3)),
    (-5.638, 0.409, None),
    (INF, 0.472, None),  # 5: stop
    (8.676, 0.55, (1.66, 20.4)),
    (4.771, 0.321, None),
    (-28.996, 1.068, (1.511, 56.8)),
    (17.139, 0.371, None),
    (2.281, 2.432, (1.544, 56)),  # 10
    (-2.049, 0.336, None),
    (-1.046, 0.748, (1.66, 20.4)),
    (-1.927, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-53.578, -2.7514e-02, -1.1174e-03, -5.368e-05, -1.7901e-04, 0.0, 0.0, 0.0),
    7: (0.87986, -3.5651e-02, 4.3575e-03, -3.1586e-03, 1.2947e-03, -2.3496e-04, 1.5078e-05, 0.0),
    8: (-55.653, 5.191e-03, -6.2241e-04, -1.3556e-03, 8.5966e-04, -1.6585e-04, 1.0814e-05, 0.0),
    9: (24.716, -9.2004e-02, 3.8694e-02, -1.4055e-02, 3.3069e-03, -4.2181e-04, 2.2388e-05, 0.0),
    10: (-7.2996, -8.4347e-03, -3.1726e-04, 2.6315e-04, -1.1955e-04, 2.3468e-05, -1.9297e-06, 0.0),
    11: (-0.68914, 6.369e-02, -2.5674e-02, 7.408e-03, -1.5267e-03, 2.081e-04, -1.6326e-05, 5.7048e-07),
    12: (-2.402, 4.2054e-02, -2.5213e-02, 8.5131e-03, -1.8585e-03, 2.3941e-04, -1.5736e-05, 4.079e-07),
    13: (-2.4975, 4.9912e-02, -1.8346e-02, 4.667e-03, -8.0105e-04, 8.3983e-05, -4.6978e-06, 1.0698e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10670833B2/embodiment-6")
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
