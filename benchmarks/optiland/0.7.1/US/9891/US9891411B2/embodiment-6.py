"""US9891411B2/embodiment-6: miniature camera lens, 5 elements, 4.296 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.296 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.18438354, 0.783, (1.545, 55.96)),
    (9.544730569, 0.0, None),
    (INF, 0.231, None),
    (35.2741465, 0.35, (1.642, 22.46)),  # 5
    (4.516340616, 0.201, None),
    (3.699286938, 0.519, (1.545, 55.96)),
    (5.161182363, 0.311, None),
    (-11.04807582, 0.701, (1.545, 55.96)),
    (-1.635488525, 0.529, None),  # 10
    (3.738242049, 0.502, (1.545, 55.96)),
    (1.214119353, 0.473, None),
    (INF, 0.42, (1.517, 64.13)),
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.510085, 2.36312e-02, 5.596452e-02, -1.412067e-01, 1.800959e-01, -1.374755e-01, 5.71601e-02, -1.065254e-02, 5.170214e-05),
    3: (-18.97419, -6.128259e-02, 9.457112e-02, -2.208158e-01, 2.222909e-01, -1.281943e-01, 4.06054e-02, -5.588977e-03, 0.0),
    5: (-89.99724, -1.10967e-01, 1.319269e-01, -2.704825e-01, 2.682916e-01, -1.413346e-01, 4.1742e-02, -5.444856e-03, 0.0),
    6: (-23.63059, -9.460181e-02, 1.880434e-01, -2.750442e-01, 2.373397e-01, -1.205163e-01, 3.420934e-02, -4.464234e-03, 0.0),
    7: (-13.85173, -7.575492e-02, 5.020606e-02, 1.866423e-02, -9.256396e-02, 8.780445e-02, -3.908749e-02, 6.390642e-03, 0.0),
    8: (-89.99999, 3.237638e-02, -1.193555e-01, 1.360785e-01, -1.169799e-01, 6.581486e-02, -2.277594e-02, 3.493045e-03, 0.0),
    10: (-4.684638, -5.558833e-02, 9.888607e-02, -9.454952e-02, 5.527296e-02, -1.760715e-02, 2.823402e-03, -1.800515e-04, 0.0),
    11: (-89.99962, -6.21316e-02, 4.891209e-03, 3.514331e-03, -9.861279e-04, 1.117681e-04, -6.045994e-06, 1.278164e-07, 0.0),
    12: (-5.415539, -4.736844e-02, 1.271774e-02, -2.539304e-03, 3.37994e-04, -2.955112e-05, 1.536896e-06, -3.57186e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9891411B2/embodiment-6")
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
