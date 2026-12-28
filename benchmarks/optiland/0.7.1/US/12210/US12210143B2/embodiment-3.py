"""US12210143B2/embodiment-3: zoom lens, 5 elements, 10.6 to 15.86 mm, f/2.84 to 4.32. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d8, d13
    1: (10.6, 2.84, 5.022, 2.705, 1.062),
    2: (15.86, 4.32, 1.129, 0.481, 7.179),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-4.77577, 1.16524e-03, -6.97864e-04, 9.74582e-05, -2.48869e-05, 3.42547e-06, -2.19563e-07, 5.33303e-09, 0.0),
    3: (-3.58505, 1.14034e-02, -6.78852e-03, 1.20416e-03, -1.13669e-04, 5.27997e-06, -3.04526e-08, -7.51335e-09, 2.30977e-10),
    4: (3.4116, 2.33373e-02, -9.01733e-03, 1.67786e-03, -2.41445e-04, 3.45804e-05, -4.22709e-06, 3.06914e-07, -9.36972e-09),
    5: (-0.128846, 1.38006e-02, -3.65302e-03, 2.83652e-04, 5.77154e-05, -2.11394e-05, 2.4414e-06, -1.07309e-07, 0.0),
    7: (0.418904, 2.22691e-04, 3.5561e-05, -6.99107e-06, 2.5005e-07, 0.0, 0.0, 0.0, 0.0),
    8: (-27.3938, 1.18643e-03, 7.45689e-05, -6.26383e-07, -9.66805e-07, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.50881e-02, -1.04853e-03, 2.7388e-04, -7.18655e-05, 6.3767e-06, 1.12529e-07, 0.0, 0.0),
    10: (0.0, 2.5967e-02, -1.29291e-02, 1.13149e-02, -5.67633e-03, 1.53243e-03, -1.61495e-04, 0.0, 0.0),
    11: (0.0, 7.28252e-03, -1.52632e-02, 1.43161e-02, -7.31252e-03, 2.00107e-03, -2.15209e-04, 7.15225e-07, 0.0),
    12: (-17.7034, -5.86206e-03, 9.65457e-04, -3.47746e-04, 1.50767e-04, -4.81118e-05, 9.86387e-06, -8.86177e-07, 0.0),
}  # fmt: skip


def rows(d5, d8, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (INF, -0.328, None),  # 1
        (5.4726, 1.36, (1.545, 56.1)),
        (13.228, 0.261, None),
        (6.972, 0.6, (1.614, 25.6)),
        (3.8078, d5, None),  # 5
        (INF, -0.185, None),  # 6: stop
        (5.9521, 2.47, (1.693, 53.2)),
        (-18.0815, d8, None),
        (-5.6644, 1.0, (1.686, 18.4)),
        (-5.9841, 0.051, None),  # 10
        (-13.6111, 1.207, (1.534, 56)),
        (7.7798, 0.153, None),
        (INF, d13, None),
        (INF, 0.3, (1.517, 64.2)),
        (INF, 0.6, None),  # 15
    ]


ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210143B2/embodiment-3")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
