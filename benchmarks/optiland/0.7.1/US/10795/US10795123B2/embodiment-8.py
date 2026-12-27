"""US10795123B2/embodiment-8: wide-angle lens, 6 elements, 1.08 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.08 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.027, 1.45, (1.804, 46.6)),  # 1
    (4.815, 2.448, None),
    (-9.796, 1.849, (1.544, 55.9)),
    (3.76, 2.968, None),
    (-33.303, 3.5, (1.639, 23.5)),  # 5
    (-5.06, 2.649, None),
    (INF, 0.066, None),  # 7: stop
    (3.552, 3.129, (1.544, 55.9)),
    (-0.883, 0.03, (1.485, 53.2)),
    (-0.874, 0.734, (1.639, 23.5)),  # 10
    (-2.391, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 1.082, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-99.0, 1.1303e-02, -7.9505e-04, 3.9757e-05, -1.3604e-06, 1.7841e-08),
    4: (-1.639, 2.3514e-02, -1.1352e-04, -4.3422e-04, 3.6166e-05, -8.2585e-07),
    5: (89.134, -1.4624e-03, 2.5245e-05, -3.0266e-06, 1.6269e-06, 0.0),
    6: (-1.5829, 1.8586e-04, 7.3599e-05, -1.6397e-06, 1.0551e-06, 0.0),
    8: (0.031272, 6.544e-03, -4.0833e-03, 4.9814e-03, -1.8274e-03, 0.0),
    9: (-0.64136, -3.2261e-01, 4.9255e-01, -1.794e-01, -2.9755e-02, 2.5476e-02),
    10: (-0.81445, -2.0461e-01, 2.2445e-01, -6.2575e-02, -1.7054e-02, 9.3746e-03),
    11: (-1.5964, -5.5284e-04, 8.5656e-03, -1.6211e-03, 1.785e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795123B2/embodiment-8")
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
