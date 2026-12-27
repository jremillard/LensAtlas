"""US10509202B2/embodiment-8: wide-angle lens, 6 elements, 1.5 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.5 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.806, 1.471, (1.607, 56.7)),  # 1
    (2.932, 0.712, None),
    (5.02, 0.517, (1.544, 56)),
    (1.48, 0.783, None),
    (2.011, 0.431, (1.671, 19.5)),  # 5
    (5.478, 0.877, None),
    (-1.527, 0.633, (1.544, 56)),
    (-2.16, -0.019, None),
    (INF, 0.075, None),  # 9: stop
    (2.72, 1.534, (1.671, 19.5)),  # 10
    (-3.047, 1.119, None),
    (5.82, 1.598, (1.671, 19.5)),
    (7.585, 0.226, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.094, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.8142, -7.0921e-04, 8.8944e-06, -3.0221e-07, 2.0391e-08, 0.0, 0.0, 0.0),
    2: (0.29772, 9.9314e-04, -2.1242e-03, 2.8068e-04, -3.0217e-05, 0.0, 0.0, 0.0),
    3: (-27.744, -4.9385e-03, 8.7794e-03, -1.6035e-03, 6.5224e-05, 3.1672e-05, -3.6622e-06, 0.0),
    4: (-1.9408, -7.2223e-02, 5.5965e-02, -2.737e-02, 9.6452e-03, -1.8771e-03, 1.3944e-04, 0.0),
    5: (-6.2092, 3.8561e-03, -2.3498e-02, -1.757e-02, 1.822e-02, -4.7517e-03, 4.0357e-04, 0.0),
    6: (-82.518, 1.9473e-02, -3.8274e-02, 1.0491e-02, 2.5282e-03, -5.6042e-04, 0.0, 0.0),
    7: (-0.25383, 1.0855e-01, -9.1646e-02, 1.2056e-01, -1.6117e-01, 1.4644e-01, -5.6428e-02, 0.0),
    8: (-2.2452, -3.3454e-02, 2.2953e-01, -9.3949e-01, 1.7917e+00, -1.6053e+00, 5.3992e-01, 0.0),
    10: (-2.794, -3.3328e-02, 1.0818e-02, 8.0372e-03, -3.1242e-02, 3.3092e-02, -1.3084e-02, 0.0),
    11: (-0.80774, -1.5394e-02, 3.5547e-03, -1.104e-03, -5.0075e-04, 6.4075e-04, -1.4679e-04, 0.0),
    12: (-40.019, -2.5578e-02, -5.2362e-03, 5.1572e-03, -5.09e-03, 1.5989e-03, -1.0638e-04, -1.2182e-05),
    13: (5.9489, -1.2848e-02, -6.373e-02, 6.0188e-02, -3.1373e-02, 8.873e-03, -1.2984e-03, 7.8309e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10509202B2/embodiment-8")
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
