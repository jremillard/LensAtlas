"""US10310223B2/embodiment-7: miniature camera lens, 6 elements, 8.38 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.38 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.65, None),  # 1: stop
    (3.421, 1.8, (1.544, 55.9)),
    (-26.0, 0.271, None),
    (-7.315, 0.646, (1.639, 23.3)),
    (-4.197, 0.1, None),  # 5
    (18.311, 1.124, (1.66, 20.4)),
    (2.219, 0.878, None),
    (27.971, 1.4, (1.639, 23.3)),
    (40.0, 0.292, None),
    (3.984, 0.909, (1.544, 55.9)),  # 10
    (22.194, 1.189, None),
    (-6.388, 0.417, (1.515, 56.5)),
    (19.537, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.243, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.066173, -1.7293e-04, -8.5768e-05, 1.0669e-05, -4.1118e-06, 4.0213e-07, 0.0, 0.0),
    3: (23.051, -2.8444e-03, 3.3015e-03, -1.3521e-03, 3e-04, -2.5505e-05, 0.0, 0.0),
    4: (-66.201, -1.3202e-02, 1.872e-02, -9.0282e-03, 2.4405e-03, -3.3712e-04, 1.8339e-05, 0.0),
    5: (-22.148, 2.7224e-02, -5.7739e-03, 2.3104e-03, -1.2372e-03, 3.4725e-04, -3.5372e-05, 0.0),
    6: (-30.52, 2.9988e-02, -2.2067e-02, 1.0079e-02, -3.4264e-03, 6.7832e-04, -5.6245e-05, 0.0),
    7: (-1.1495, -2.6743e-02, 1.2529e-02, -4.0927e-03, 8.1521e-04, -5.5433e-05, 0.0, 0.0),
    8: (88.645, -7.188e-03, 3.5086e-03, -5.8003e-04, 2.7623e-05, 1.0164e-05, 0.0, 0.0),
    9: (-49.096, -4.9496e-02, 3.3758e-02, -1.5867e-02, 4.6573e-03, -7.9691e-04, 7.087e-05, -2.2984e-06),
    10: (-15.629, -3.8354e-02, 2.9031e-02, -1.1171e-02, 2.2055e-03, -2.4091e-04, 1.3181e-05, -2.6371e-07),
    11: (58.378, -2.3781e-02, 1.4459e-02, -2.4618e-03, -2.8425e-04, 1.4083e-04, -1.6885e-05, 6.8378e-07),
    12: (3.4663, -5.2045e-02, 3.1064e-02, -7.0262e-03, 9.3458e-04, -7.2199e-05, 2.9199e-06, -4.2038e-08),
    13: (22.356, -5.0696e-02, 1.7755e-02, -3.2723e-03, 3.8954e-04, -3.2369e-05, 2.1307e-06, -7.9033e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-7")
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
