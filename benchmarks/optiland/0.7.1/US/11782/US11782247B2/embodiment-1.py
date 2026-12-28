"""US11782247B2/embodiment-1: miniature camera lens, 5 elements, 3.592 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.592 / 2
HALF_FIELD = 38.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.32, None),  # 1: stop
    (1.251, 0.615, (1.5445, 55.99)),
    (9.368, 0.061, None),
    (-26.151, 0.225, (1.6614, 20.41)),
    (4.845, 0.289, None),  # 5
    (13.276, 0.273, (1.6614, 20.41)),
    (10.572, 0.278, None),
    (-5.523, 0.904, (1.5445, 55.99)),
    (-1.064, 0.312, None),
    (-1.864, 0.292, (1.5352, 56.09)),  # 10
    (2.054, 0.357, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.399, -2.9805e-02, 1.688e-02, -6.9213e-02, -3.5706e-02, 6.4931e-02, 7.3217e-02, -1.834e-01),
    3: (-71.869, -8.015e-02, 3.6154e-01, -9.0927e-01, 9.6807e-01, 3.5487e-01, -2.0579e+00, 1.351e+00),
    4: (-128.75, -6.9272e-02, 7.5108e-01, -2.6852e+00, 6.4262e+00, -8.9653e+00, 6.2401e+00, -1.5465e+00),
    5: (27.806, -2.1185e-02, 5.419e-01, -2.66e+00, 9.6992e+00, -2.089e+01, 2.4486e+01, -1.212e+01),
    6: (138.03, -2.9463e-01, 4.9876e-01, -4.5752e+00, 1.9908e+01, -4.7479e+01, 5.8904e+01, -3.0118e+01),
    7: (113.36, -2.1449e-01, 2.8685e-02, -3.3741e-01, 1.2419e+00, -2.161e+00, 2.0126e+00, 7.3268e-01),
    8: (-45.138, -8.8937e-02, 3.6288e-02, -5.1507e-02, 2.7321e-02, 8.1813e-03, 6.7466e-03, -7.0116e-03),
    9: (-0.97045, 2.2897e-01, -2.2548e-01, 2.2464e-01, -1.183e-01, 3.1201e-02, -3.6272e-03, 9.5881e-05),
    10: (-11.316, -1.3132e-01, 8.4316e-02, -2.5724e-02, 5.648e-03, -1.0178e-03, 1.2474e-04, -6.8909e-06),
    11: (-17.309, 9.5265e-02, 5.4348e-02, -2.6509e-02, 8.2786e-03, -1.6308e-03, 1.7993e-04, -8.1788e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11782247B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
