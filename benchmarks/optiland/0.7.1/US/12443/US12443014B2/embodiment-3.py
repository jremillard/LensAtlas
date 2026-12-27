"""US12443014B2/embodiment-3: telephoto lens, 5 elements, 21.34 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 21.34 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.337, None),  # 1: stop
    (6.2865, 1.226, (1.544, 56)),
    (11.4635, 0.06, None),
    (6.7974, 1.33, (1.544, 56)),
    (-244.7252, 0.089, None),  # 5
    (60.5218, 0.53, (1.614, 26)),
    (15.1142, 0.06, None),
    (3.3078, 0.469, (1.639, 23.5)),
    (2.0367, 0.901, None),
    (7.8633, 0.634, (1.68, 18.2)),  # 10
    (12.1579, 1.518, None),
    (INF, 0.73, None),
    (INF, 13.0, (1.517, 64.2)),
    (INF, 1.286, None),
    (INF, 0.333, (1.516, 64.1)),  # 15
    (INF, 1.478, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.276161, 2.23735e-04, -3.26946e-05, -8.23694e-07, -2.84446e-08, 4.7923e-10, 0.0, 0.0),
    3: (-5.44859, -7.62815e-05, -3.85404e-05, -3.7652e-07, 2.63352e-08, 6.16768e-10, 3.47786e-11, -1.3996e-12),
    4: (-3.8575, 9.10025e-04, 7.61465e-05, 1.25984e-06, -8.76838e-08, 1.95457e-09, 3.84796e-10, -2.87912e-11),
    5: (-1.0, 1.13108e-03, 4.92313e-05, 1.6456e-06, 3.65748e-09, -5.50406e-09, -3.43984e-10, 0.0),
    6: (-1.0, 7.67425e-04, 3.70412e-05, -5.83961e-07, 3.66029e-08, 4.53141e-09, -2.64579e-10, 0.0),
    7: (18.8216, 4.83774e-03, 2.38604e-05, 8.27777e-06, -2.97437e-07, 6.21039e-08, -6.7493e-09, -2.45844e-10),
    8: (-2.93099, -3.81804e-03, 3.15972e-04, 1.87676e-05, -1.71858e-06, 7.07146e-08, -8.03043e-09, -1.86367e-10),
    9: (-1.50155, -4.41782e-03, 3.35505e-04, -3.32028e-05, 3.05575e-06, 1.44902e-08, 1.70045e-08, -3.02188e-09),
    10: (3.56663, 8.22129e-03, -3.71551e-04, -2.51927e-05, 1.48688e-06, -1.28067e-07, 2.42748e-08, 4.10847e-11),
    11: (8.25838, 5.14868e-03, -8.79143e-05, -7.25464e-06, 1.05564e-06, -2.0109e-07, -2.60108e-08, 5.35605e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12443014B2/embodiment-3")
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
