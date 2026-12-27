"""US8760776B2/embodiment-1: miniature camera lens, 4 elements, 1.83 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.83 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.103, None),  # 1: stop
    (0.69798, 0.296, (1.544, 55.9)),
    (1.7675, 0.14, None),
    (-40.0, 0.2, (1.634, 23.8)),
    (3.4956, 0.17, None),  # 5
    (-1.77486, 0.386, (1.544, 55.9)),
    (-0.45164, 0.148, None),
    (-48.997468, 0.151, (1.544, 55.9)),
    (0.586883, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0230639, 1.01255e-01, 1.01268e+00, -7.28074e-01, 5.10972e+00, 0.0, 0.0, 0.0),
    3: (-64.0089, 1.36386e+00, -1.23461e+01, 8.7517e+01, -2.99976e+02, 0.0, 0.0, 0.0),
    4: (-10.375, -8.37712e-01, -6.39382e+00, -1.62265e+01, 5.19864e+02, -2.33163e+03, 0.0, 0.0),
    5: (50.0, -2.17028e-01, -4.5923e+00, 1.1261e+01, 0.0, 0.0, 0.0, 0.0),
    6: (1.03451, 1.54049e-01, 3.86754e+00, 3.16653e+00, -2.98162e+02, 1.70372e+03, -4.24391e+03, 4.32651e+03),
    7: (-3.69369, -8.79702e-01, 5.6965e+00, -8.45199e+00, -3.67967e+00, -1.12074e+01, 1.10455e+02, -1.24463e+02),
    8: (1.0, -4.32267e-02, -1.52547e-01, -1.89799e-02, 6.04631e-01, -6.2546e-01, 2.27053e-01, -2.71139e-02),
    9: (-7.69483, -4.65002e-01, 7.12124e-01, -1.01281e+00, 8.86982e-01, -4.68277e-01, 1.31208e-01, -1.24908e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-1")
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
