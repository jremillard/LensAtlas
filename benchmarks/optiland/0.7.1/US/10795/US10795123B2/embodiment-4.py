"""US10795123B2/embodiment-4: wide-angle lens, 6 elements, 0.95 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.95 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.239, 1.303, (1.639, 55.4)),  # 1
    (5.256, 1.887, None),
    (-6.634, 1.686, (1.544, 55.9)),
    (3.266, 2.546, None),
    (15.608, 2.47, (1.639, 23.3)),  # 5
    (-7.375, 1.888, None),
    (INF, 0.341, None),  # 7: stop
    (3.929, 2.305, (1.544, 55.9)),
    (-0.507, 0.04, (1.485, 53.2)),
    (-0.518, 0.611, (1.639, 23.5)),  # 10
    (-1.45, 1.2, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.806, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-80.771, 1.1521e-02, -7.8122e-04, 4.0106e-05, -1.3892e-06, 1.7547e-08),
    4: (-0.95353, 2.3017e-02, -2.0463e-04, -4.4213e-04, 3.6104e-05, -8.2554e-07),
    5: (-38.476, -3.0672e-03, 2.6031e-04, -1.4023e-05, 1.0161e-06, 0.0),
    6: (-1.7067, 1.2486e-03, -2.2357e-04, 6.7902e-05, -2.7438e-06, 0.0),
    8: (1.7021, -4.2072e-03, -6.1316e-03, 3.9294e-03, -2.7576e-04, 0.0),
    9: (-0.88067, 3.4126e-02, 2.3548e-01, -3.1997e-02, -5.0366e-02, 2.5476e-02),
    10: (-0.97856, -7.6505e-02, 1.7781e-01, -2.1242e-02, -2.9452e-02, 9.3746e-03),
    11: (-1.1771, 1.6598e-02, 7.6848e-03, -2.5779e-03, 2.5543e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795123B2/embodiment-4")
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
