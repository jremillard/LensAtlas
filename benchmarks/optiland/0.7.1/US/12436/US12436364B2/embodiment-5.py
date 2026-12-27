"""US12436364B2/embodiment-5: telephoto lens, 4 elements, 17.33 mm, f/2.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 17.33 / 2.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.559, None),  # 1: stop
    (8.3295, 1.374, (1.589, 61.3)),
    (86.9565, 0.065, None),
    (4.3814, 0.833, (1.544, 56)),
    (8.0701, 0.04, None),  # 5
    (4.0627, 0.668, (1.614, 25.6)),
    (2.397, 0.9, None),
    (-14.8217, 0.59, (1.686, 18.4)),
    (-17.6079, 0.59, None),
    (INF, 0.352, None),  # 10
    (INF, 12.912, (1.516, 64.1)),
    (INF, 0.51, None),
    (INF, 0.21, (1.516, 64.1)),
    (INF, 1.351, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (0.165731, 1.058571e-04, -4.994024e-05, 2.415494e-06, 1.30159e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, -1.627241e-03, 7.958684e-06, 1.813571e-05, 2.313963e-06, -8.423874e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.88304, 1.0008e-03, 1.623365e-03, -4.909223e-04, 1.387254e-04, -3.544254e-05, 4.936177e-06, -2.571955e-07, 0.0, 0.0, 0.0),
    5: (-4.94381, -3.854953e-03, 1.495121e-02, -1.285786e-02, 8.138072e-03, -3.705124e-03, 1.128636e-03, -2.223851e-04, 2.717304e-05, -1.872072e-06, 5.561505e-08),
    6: (-2.23818, -4.269422e-03, 6.963412e-03, -1.008085e-02, 7.917298e-03, -4.064997e-03, 1.373672e-03, -2.971793e-04, 3.935617e-05, -2.902208e-06, 9.138561e-08),
    7: (0.0, -1.022605e-03, -1.007366e-02, 1.2537e-03, 2.189676e-03, -2.078876e-03, 9.687471e-04, -2.473315e-04, 3.236435e-05, -1.693455e-06, 0.0),
    8: (0.0, 1.828119e-02, -4.551068e-03, 6.470735e-04, 8.038332e-04, -7.964938e-04, 3.730757e-04, -9.559052e-05, 1.267487e-05, -6.823082e-07, 0.0),
    9: (0.0, 1.217684e-02, -2.370209e-03, 2.125557e-04, 5.861008e-04, -5.104099e-04, 2.257036e-04, -5.816519e-05, 8.122677e-06, -4.765502e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436364B2/embodiment-5")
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
