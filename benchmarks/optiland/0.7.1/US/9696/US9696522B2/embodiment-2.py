"""US9696522B2/embodiment-2: wide-angle lens, 5 elements, 1.23 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.23 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.115, 0.85, (1.788, 47.5)),  # 1
    (3.331, 1.552, None),
    (14.859, 0.75, (1.544, 55.9)),
    (1.998, 1.027, None),
    (4.97, 2.226, (2.002, 20.7)),  # 5
    (56.338, 1.674, None),
    (INF, 0.275, None),  # 7: stop
    (2.65, 1.372, (1.544, 55.9)),
    (-0.595, 0.07, None),
    (-0.547, 1.081, (1.639, 23.5)),  # 10
    (-1.437, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.6, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.087, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (8.8818, 2.4637e-02, -5.0123e-03, 7.1385e-04, -7.0362e-05, 4.3423e-06, -1.2856e-07, 0.0),
    4: (-0.77009, 2.364e-02, -3.216e-03, 3.3096e-04, -1.5612e-04, 1.2008e-05, 2.2566e-07, 0.0),
    5: (2.0517, 1.3783e-03, 8.9419e-04, -1.5171e-04, -3.4552e-05, 4.3874e-06, -1.3839e-08, -2.0729e-10),
    6: (-1.0, 1.0858e-02, -1.276e-03, -3.4873e-04, 1.4926e-04, 3.4399e-06, -4.3707e-16, -8.0618e-18),
    8: (-21.054, 9.661e-02, -6.1612e-02, -1.1153e-01, 3.0044e-01, -2.5518e-01, 0.0, 0.0),
    9: (-0.86216, 9.4525e-01, -1.1323e+00, 8.4846e-01, -3.3252e-01, 8.486e-02, 7.588e-02, 0.0),
    10: (-1.9123, 3.0429e-01, -5.9312e-01, 4.4429e-01, -1.1627e-01, 9.4345e-03, -8.6098e-03, 0.0),
    11: (-0.59991, 8.7235e-02, -2.4183e-02, 1.5537e-02, -2.8897e-03, 5.5555e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9696522B2/embodiment-2")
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
