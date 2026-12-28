"""US12210143B2/embodiment-2: zoom lens, 5 elements, 10.04 to 15.01 mm, f/2.8 to 4. Optiland 0.7.1.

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
    1: (10.04, 2.8, 4.042, 3.492, 1.247),
    2: (15.01, 4.0, 1.203, 0.132, 7.446),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-4.09707, -1.23067e-04, -2.44136e-04, 1.5385e-05, -3.31181e-06, 1.82042e-07, -1.35754e-09, -2.83426e-10, 0.0),
    3: (-4.03044, -3.03914e-03, -1.04433e-04, 1.47558e-05, -8.52587e-06, 9.32647e-07, -3.97576e-08, 8.51756e-10, -1.77976e-11),
    4: (2.74235, 1.02144e-02, -2.62362e-03, 3.73409e-04, 2.16759e-06, -1.52807e-05, 2.95345e-06, -3.53315e-07, 2.05189e-08),
    5: (-0.176335, 1.22336e-02, -2.35384e-03, -3.60038e-04, 4.49769e-04, -1.21916e-04, 9.36372e-06, 6.68184e-08, 0.0),
    9: (-22.983, -2.40593e-05, -2.12248e-04, 2.74701e-03, -1.60921e-03, 3.8231e-04, -3.23594e-05, 0.0, 0.0),
    10: (5.02212, -1.86465e-02, 1.79724e-02, 1.3201e-03, -3.28753e-03, 7.56879e-04, -4.17469e-05, 0.0, 0.0),
    11: (-7.78055, -3.02787e-02, 3.75468e-02, -1.19738e-02, 6.65059e-04, 4.84591e-04, -1.69267e-04, 1.79412e-05, 0.0),
    12: (-6.76335, -1.18266e-02, 2.11311e-02, -1.6941e-02, 8.01155e-03, -2.39402e-03, 3.80491e-04, -2.47224e-05, 0.0),
}  # fmt: skip


def rows(d5, d8, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (INF, -0.376, None),  # 1
        (5.3844, 1.625, (1.545, 56.1)),
        (11.9925, 0.743, None),
        (6.5623, 0.6, (1.614, 26)),
        (3.2009, d5, None),  # 5
        (INF, -0.105, None),  # 6: stop
        (9.4625, 2.424, (1.803, 46.8)),
        (-11.5128, d8, None),
        (11.093, 1.0, (1.669, 19.5)),
        (7.4006, 0.265, None),  # 10
        (10.3336, 0.6, (1.544, 56)),
        (5.1335, 0.157, None),
        (INF, d13, None),
        (INF, 0.21, (1.517, 64.2)),
        (INF, 0.6, None),  # 15
    ]


ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210143B2/embodiment-2")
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
