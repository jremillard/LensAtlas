"""US12541080B2/embodiment-7: telephoto lens, 4 elements, 18.25 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 18.25 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.725, None),  # 1: stop
    (4.8835, 1.685, (1.545, 56.1)),
    (-58.7888, 0.9, None),
    (-3.3754, 1.312, (1.639, 23.5)),
    (-21.0376, 0.696, None),  # 5
    (3.6921, 0.658, (1.66, 20.4)),
    (4.1762, 0.286, None),
    (INF, -0.092, None),
    (4.6475, 1.203, (1.587, 28.3)),
    (6.2138, 6.411, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0288709, 5.4732957e-04, -7.1676285e-05, 1.0250907e-05, -4.5426546e-06, 7.9591753e-07, -5.6906566e-08, 0.0),
    3: (0.0, 6.9289483e-03, -1.0255398e-03, 8.3577644e-05, -1.1718238e-05, 4.4437911e-06, -7.3802333e-07, 3.5208686e-08),
    4: (-8.54342, 9.095244e-03, -2.7557159e-03, 4.7658033e-04, -2.2262259e-05, -4.5666442e-06, 6.3374157e-07, -2.6828679e-08),
    5: (50.3312, 9.7409867e-03, -2.3557073e-03, -1.4302964e-05, 1.8598904e-04, -4.8203678e-05, 5.3212892e-06, -2.3144096e-07),
    6: (-5.45453, -1.468745e-02, 6.4309376e-03, -1.9245974e-03, 3.3514441e-04, -2.4113641e-05, 1.1989278e-06, -1.3367191e-07),
    7: (-10.4991, -3.317835e-02, 1.7316442e-02, -4.8237207e-03, 5.5483658e-04, 2.5712716e-05, -8.3868843e-06, 3.65039e-07),
    9: (2.76619, -4.1889514e-02, 1.1137592e-02, -2.0735121e-03, -3.9290027e-04, 2.1814611e-04, -3.1899625e-05, 1.5476062e-06),
    10: (3.35843, -8.5032788e-03, -8.5024029e-04, 3.7995195e-04, -2.0171145e-04, 5.8252659e-05, -8.3503559e-06, 4.621035e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541080B2/embodiment-7")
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
