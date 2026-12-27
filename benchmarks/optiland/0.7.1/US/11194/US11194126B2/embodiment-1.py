"""US11194126B2/embodiment-1: wide-angle lens, 5 elements, 0.73 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.73 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.217, 0.55, (1.641, 19.5)),  # 1
    (2.388, 0.06, None),
    (-9.018, 0.182, (1.535, 56)),
    (1.489, 0.516, None),
    (INF, 0.07, None),  # 5: stop
    (126.317, 0.512, (1.594, 26)),
    (-0.475, 0.152, None),
    (-0.267, 0.329, (1.594, 26)),
    (-0.672, 0.01, None),
    (0.508, 0.57, (1.594, 26)),  # 10
    (4.305, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.19266, 1.4723e-01, -1.3614e-01, 5.9312e-02, 0.0, 0.0, 0.0, 0.0),
    2: (3.0338, 3.4252e-03, 2.2085e-01, -8.5589e-02, 0.0, 0.0, 0.0, 0.0),
    3: (95.526, 1.0811e+00, -1.0739e+00, 1.6562e+00, 0.0, 0.0, 0.0, 0.0),
    4: (-0.062717, 2.2527e+00, -4.0918e+00, 1.6138e+01, 0.0, 0.0, 0.0, 0.0),
    6: (-99.0, -1.2285e+00, 5.7109e+00, -1.0084e+02, 3.1395e+02, 0.0, 0.0, 0.0),
    7: (-0.89422, 1.2899e+00, -9.7248e+00, 3.8018e+01, -5.9261e+01, -8.9557e+01, 2.6284e+02, 0.0),
    8: (-2.6011, 2.177e-01, -1.1885e+01, 6.4982e+01, -1.3194e+02, 1.1776e+02, -3.7366e+01, 0.0),
    9: (-0.75366, -4.3537e-01, 1.2972e+00, -8.5803e+00, 2.576e+01, -3.2418e+01, 1.6291e+01, 0.0),
    10: (-4.2023, 1.9967e-01, -2.8715e-02, -8.5522e-01, 1.1009e+00, -4.656e-01, 0.0, 0.0),
    11: (-87.516, 6.1715e-01, -1.3647e+00, 1.3958e+00, -1.9817e+00, 3.0166e+00, -2.4155e+00, 7.1036e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194126B2/embodiment-1")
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
