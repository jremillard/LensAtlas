"""US10222516B2/embodiment-10: miniature camera lens, 5 elements, 3.3 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.3 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.224, None),  # 1: stop
    (1.226, 0.412, (1.544, 55.9)),
    (7.602, 0.101, None),
    (10.744, 0.205, (1.661, 20.4)),
    (2.825, 0.306, None),  # 5
    (-13.901, 0.233, (1.661, 20.4)),
    (-23.338, 0.524, None),
    (11.306, 0.453, (1.544, 55.9)),
    (-1.273, 0.318, None),
    (-3.636, 0.271, (1.544, 55.9)),  # 10
    (1.261, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.331961, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.27802, 7.5762e-03, -2.0732e-02, 8.155e-02, -6.9242e-01, 1.5115e+00, -1.66e+00, 0.0),
    3: (2.4592, -1.3668e-01, 1.2707e-01, 2.8112e-01, -1.6619e+00, 1.7795e+00, -7.9517e-01, 0.0),
    4: (-89.637, -1.3286e-01, 5.6211e-01, 3.1724e-02, -1.6589e+00, 1.6245e+00, 0.0, 0.0),
    5: (-1.8997, -6.2324e-02, 6.7337e-01, -4.8487e-01, 1.7913e-01, 2.8255e-01, -1.567e+00, 0.0),
    6: (20.0, -3.9979e-01, 8.9943e-02, 4.4677e-01, -1.5839e+00, 2.8836e+00, 0.0, 0.0),
    7: (-89.496, -2.7674e-01, 3.5663e-02, 2.2566e-01, -6.4965e-01, 1.2484e+00, -6.8854e-01, -3.9396e-04),
    8: (-62.087, 2.4986e-02, -1.9786e-02, -4.364e-02, 2.2074e-02, -1.0922e-03, -4.7323e-04, 0.0),
    9: (-8.6987, -9.5913e-02, 3.4374e-01, -3.265e-01, 1.5559e-01, -4.2398e-02, 6.3123e-03, -2.5434e-05),
    10: (-8.7613, -3.0705e-01, 3.6024e-01, -1.813e-01, 5.0197e-02, -7.993e-03, 6.922e-04, 0.0),
    11: (-11.174, -1.8423e-01, 1.4821e-01, -7.4451e-02, 2.2964e-02, -4.2803e-03, 4.38e-04, -1.8651e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10222516B2/embodiment-10")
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
