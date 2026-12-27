"""US9726858B2/embodiment-5: miniature camera lens, 6 elements, 6 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.492, None),  # 1: stop
    (1.404, 0.699, (1.544, 55.9)),
    (27.876, 0.13, None),
    (6.345, 0.251, (1.639, 23.5)),
    (1.69, 0.283, None),  # 5
    (5.684, 0.258, (1.544, 55.9)),
    (7.378, 0.969, None),
    (-6.582, 0.252, (1.53, 55.8)),
    (-5.625, 0.332, None),
    (-7.435, 0.493, (1.639, 23.5)),  # 10
    (-3.755, 0.233, None),
    (-1.643, 0.444, (1.535, 55.7)),
    (-5.378, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.375, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.15024, 1.463e-02, -1.572e-02, 4.7826e-02, -4.4836e-02, 2.2079e-02, 0.0),
    3: (-16.404, -1.305e-03, 1.1545e-01, -1.8745e-01, 1.9734e-01, -8.5462e-02, -2.0381e-07),
    4: (14.492, -1.1482e-01, 3.106e-01, -3.5867e-01, 3.2504e-01, -1.7621e-01, 0.0),
    5: (0.56982, -1.4235e-01, 4.6064e-01, -5.3633e-01, 9.4413e-01, -6.1113e-01, -4.264e-04),
    6: (-58.935, 6.697e-02, 1.0747e-01, 5.774e-02, 7.7884e-02, -1.2053e-01, 0.0),
    7: (-11.845, 9.3915e-02, 1.83e-01, -3.0964e-01, 4.7705e-01, -2.6276e-01, -6.9105e-04),
    8: (-22.576, 1.6295e-02, 8.8372e-03, -1.181e-03, 8.1622e-04, 0.0, 0.0),
    9: (7.9104, 1.8688e-02, 4.3719e-03, 3.4961e-03, -2.6288e-05, 0.0, 0.0),
    10: (25.9, 2.7951e-02, -1.1655e-01, 8.0476e-02, -3.0142e-02, 5.8673e-03, -3.705e-05),
    11: (-4.8261, 1.1156e-03, -1.2706e-01, 9.5862e-02, -3.5747e-02, 5.7699e-03, -5.6938e-06),
    12: (-5.9433, -3.4855e-01, 3.4511e-01, -1.7005e-01, 4.138e-02, -3.7298e-03, 4.5157e-05),
    13: (-50.579, -2.4558e-01, 2.5839e-01, -1.3106e-01, 3.6249e-02, -5.375e-03, 3.3703e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-5")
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
