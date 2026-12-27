"""US12306465B2/embodiment-4: miniature camera lens, 5 elements, 6.26 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.26 / 1.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (10.8265, 2.3, (1.544, 56)),
    (-15.6761, 1.214, None),
    (-2.6556, 1.627, (1.686, 18.4)),
    (-4.5463, 0.08, None),  # 5
    (3.3275, 2.9, (1.62, 60.3)),
    (47.8469, 0.08, None),
    (298.5075, 1.0, (1.66, 20.4)),
    (12.25, 0.312, None),
    (3.1942, 0.5, (1.669, 19.5)),  # 10
    (2.7217, 1.674, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.41673, -3.3582e-03, -2.39839e-04, 1.43279e-05, -4.4321e-06, 0.0, 0.0),
    3: (15.3968, -5.75313e-03, -2.14634e-04, 1.38322e-05, -2.18132e-08, 0.0, 0.0),
    4: (-0.642876, 1.26891e-02, -1.9284e-03, 1.88479e-04, -5.19851e-06, 0.0, 0.0),
    5: (-3.55478, -5.31819e-04, -2.98077e-04, 2.69671e-05, -6.58759e-07, 0.0, 0.0),
    6: (-0.510679, -4.09647e-03, 1.59361e-04, -1.3886e-05, 4.86436e-08, 0.0, 0.0),
    7: (-50.0, -1.74209e-03, 7.13284e-05, -6.34888e-06, 1.42844e-07, 0.0, 0.0),
    8: (-50.0, 2.69797e-03, -2.14183e-05, -1.33513e-06, -3.08932e-08, -7.37927e-09, 0.0),
    9: (6.86372, 1.02873e-02, 7.29058e-05, -4.19581e-06, -7.47669e-07, 5.69045e-08, 1.00941e-08),
    10: (-0.32397, -4.23713e-03, -7.51821e-04, 8.95222e-06, 8.76339e-07, 9.20046e-08, 1.89283e-08),
    11: (-1.04308, -3.94995e-03, -5.37391e-04, -4.1018e-05, 1.34328e-05, -8.84942e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12306465B2/embodiment-4")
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
