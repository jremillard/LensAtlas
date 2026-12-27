"""US10795123B2/embodiment-2: wide-angle lens, 6 elements, 1.32 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.32 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.349, 1.262, (1.587, 61.3)),  # 1
    (4.329, 2.006, None),
    (-11.054, 1.022, (1.544, 56)),
    (3.494, 2.047, None),
    (-22.945, 3.6, (1.669, 19.5)),  # 5
    (-5.59, 1.641, None),
    (INF, 0.065, None),  # 7: stop
    (3.298, 2.476, (1.544, 56)),
    (-1.133, 0.03, (1.485, 53.2)),
    (-1.134, 0.692, (1.639, 23.5)),  # 10
    (-3.08, 1.74, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 1.003, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.473, 1.7965e-04, -1.5965e-06, 4.2501e-08, -2.4147e-10, 0.0),
    2: (-0.33, 4.6578e-04, -2.5709e-05, -1.2212e-05, 7.1465e-07, 0.0),
    3: (-98.979, 1.2006e-02, -1.1286e-03, 7.3309e-05, -3.3628e-06, 6.3603e-08),
    4: (0.50713, 1.967e-02, -4.9483e-04, 7.7724e-04, -5.7737e-05, -1.4906e-05),
    5: (95.63, -3.8915e-03, 2.3199e-04, -1.5501e-05, -8.9198e-07, 0.0),
    6: (0.23947, -1.0483e-04, -2.2288e-04, 2.1848e-04, -3.1931e-05, 0.0),
    8: (-2.971, 1.4046e-02, -1.8439e-03, 3.3785e-03, -1.2218e-03, 0.0),
    9: (-0.40967, -9.6365e-02, 9.8575e-02, 1.6837e-02, -6.5328e-02, 2.5476e-02),
    10: (-0.82539, -1.2059e-01, 9.2014e-02, -3.1057e-02, -1.7678e-02, 9.3746e-03),
    11: (-1.1547, -1.4479e-03, 9.162e-03, -3.1946e-03, 5.2352e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795123B2/embodiment-2")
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
