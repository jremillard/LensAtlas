"""US12681273B2/embodiment-4: wide-angle lens, 8 elements, 2.61 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 2.61 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.5637, 0.65, (1.772, 49.6)),  # 1
    (2.05, 1.56, None),
    (-3.2953, 0.517, (1.669, 19.5)),
    (-7.5907, 0.19, None),
    (INF, 0.078, None),  # 5
    (-8.0251, 1.247, (1.614, 25.7)),
    (-3.4543, 0.643, None),
    (INF, 0.1, None),  # 8: stop
    (28.4677, 1.426, (1.589, 61.2)),
    (-5.9946, 0.664, None),  # 10
    (3.5453, 2.42, (1.544, 55.9)),
    (-2.0892, 0.029, (1.485, 53.2)),
    (-3.6604, 0.5, (1.669, 19.5)),
    (6.5501, 0.15, None),
    (INF, 0.589, None),  # 15
    (4.1259, 1.497, (1.544, 55.9)),
    (19.6448, 0.14, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.289, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-6.28987, 6.714703e-02, -3.64496e-02, 1.468172e-02, -4.341399e-03, 7.839487e-04, -6.865577e-05, 1.537213e-06),
    4: (19.1862, 1.228193e-01, -4.632698e-02, 1.89324e-02, -3.81683e-03, 2.317449e-03, -1.635881e-03, 4.611544e-04),
    6: (-2.6411, 3.633391e-02, -3.635793e-02, 3.90573e-02, -2.555923e-02, 1.214427e-02, -3.61002e-03, 5.462353e-04),
    7: (-6.73936, -9.103786e-03, 2.65495e-03, 3.176694e-03, -4.391962e-03, 3.044306e-03, -1.113878e-03, 1.629974e-04),
    9: (-90.0, 1.059834e-02, -5.148688e-04, -2.195763e-04, -1.197162e-04, 1.004225e-07, 0.0, 0.0),
    10: (3.0061, -3.094554e-02, 1.00127e-02, -2.892433e-03, 5.94379e-04, -7.958156e-05, 0.0, 0.0),
    11: (-8.89545, -1.13299e-02, 2.922743e-03, -3.376437e-03, 2.362186e-03, -8.806166e-04, 1.70075e-04, -1.397493e-05),
    12: (-25.119, -1.61989e-01, 2.847211e-01, -2.98654e-01, 1.543239e-01, -4.115537e-02, 5.362147e-03, -2.64639e-04),
    13: (1.11039, -1.069014e-01, 1.199071e-01, -9.117666e-02, 4.004912e-02, -9.730354e-03, 1.141477e-03, -4.542753e-05),
    14: (-67.9088, -2.886517e-02, 1.183337e-02, -2.350184e-03, -1.247953e-04, 1.24191e-04, -1.762472e-05, 8.160036e-07),
    16: (-20.0683, 9.603281e-03, -1.684868e-02, 7.17212e-03, -1.754249e-03, 2.475825e-04, -1.830156e-05, 5.442487e-07),
    17: (-0.104025, 7.863471e-03, -9.220282e-03, 2.723077e-03, -4.732888e-04, 4.81144e-05, -2.601004e-06, 5.673849e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12681273B2/embodiment-4")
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
