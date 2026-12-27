"""US10025070B2/embodiment-10: miniature camera lens, 6 elements, 4.24 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (1.567, 0.559, (1.544, 55.9)),
    (3.076, 0.042, None),
    (4.542, 0.226, (1.65, 21.4)),
    (5.719, 0.503, None),  # 5
    (-93.0, 0.24, (1.614, 25.6)),
    (-155.0, 0.311, None),
    (-1.41, 0.62, (1.544, 55.9)),
    (-0.963, 0.086, None),
    (-6.312, 0.32, (1.634, 23.8)),  # 10
    (177.0, 0.051, None),
    (2.384, 0.589, (1.535, 55.7)),
    (1.287, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.84, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0074, -4.8528e-02, 4.1283e-02, -2.104e-01, 2.5945e-01, -1.6567e-01, -5.9039e-03, 0.0),
    3: (-12.472, -1.4008e-01, 2.3698e-02, 2.1155e-01, -4.5253e-01, 3.2434e-01, -8.6034e-02, 0.0),
    4: (-20.0, -1.5715e-01, 1.7977e-01, 2.0588e-01, -6.558e-01, 6.5102e-01, -2.1035e-01, 0.0),
    5: (-13.521, -2.4684e-02, 1.164e-01, 2.0905e-01, -6.7862e-01, 7.6088e-01, -2.5157e-01, 0.0),
    6: (-7.6774, -1.524e-01, -3.1034e-01, 8.668e-01, -1.9898e+00, 2.0484e+00, -7.0658e-01, 1.5015e-02),
    7: (-20.0, -9.4759e-02, -2.12e-01, 5.806e-01, -1.0286e+00, 9.3308e-01, -3.492e-01, 3.9843e-02),
    8: (-4.93, -1.5188e-01, 2.0738e-01, -7.9702e-02, 1.8006e-02, -7.314e-03, 3.0253e-04, 0.0),
    9: (-1.3143, -3.3776e-02, 1.9571e-01, -3.8162e-01, 4.4027e-01, -2.5216e-01, 6.8179e-02, -7.0829e-03),
    10: (-1.1064, 9.0424e-03, -5.6054e-02, 1.996e-02, -2.8929e-03, 9.0069e-05, -1.5435e-08, 0.0),
    11: (-15.351, -5.2301e-02, -3.9899e-02, 2.7397e-02, -8.6901e-03, 2.4376e-03, -4.5901e-04, 3.3211e-05),
    12: (-66.095, -7.2967e-02, -3.106e-02, 3.0432e-02, -8.4011e-03, 1.04e-03, -5.2316e-05, 3.4821e-07),
    13: (-10.483, -5.9824e-02, 1.4031e-02, -1.6866e-03, -3.0301e-04, 1.3317e-04, -1.7384e-05, 8.0751e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025070B2/embodiment-10")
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
