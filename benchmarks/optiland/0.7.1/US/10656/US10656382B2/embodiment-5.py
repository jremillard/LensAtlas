"""US10656382B2/embodiment-5: wide-angle lens, 5 elements, 1.78 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.78 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-20.0, 0.436, (1.544, 55.9)),  # 1
    (2.515, 0.442, None),
    (INF, 0.036, None),  # 3: stop
    (4.857, 0.789, (1.544, 55.9)),
    (-1.036, 0.03, None),  # 5
    (2.418, 0.25, (1.639, 23.5)),
    (1.218, 0.251, None),
    (-5.652, 1.078, (1.544, 55.9)),
    (-0.664, 0.035, None),
    (1.529, 0.352, (1.639, 23.5)),  # 10
    (0.551, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.1102, 2.7778e-01, -2.0368e-01, 1.4088e-01, -4.8469e-02, 3.3165e-03, 0.0, 0.0),
    2: (-90.0, 1.0927e+00, -1.6538e+00, 2.8228e+00, -6.1958e-01, 0.0, 0.0, 0.0),
    4: (1.1779, 4.4507e-02, -7.6577e-01, 2.777e+00, -6.1336e+00, 0.0, 0.0, 0.0),
    5: (-3.0234, -7.2308e-01, 2.4402e+00, -7.2056e+00, 1.0429e+01, -6.7177e+00, 0.0, 0.0),
    6: (-89.569, -4.0134e-01, 3.0335e-01, -3.3244e-01, -3.8858e-01, 5.7432e-01, 0.0, 0.0),
    7: (-5.4666, -3.0846e-01, 4.6713e-01, -5.3439e-01, 2.815e-01, -4.8994e-02, 0.0, 0.0),
    8: (-99.441, 1.9735e-01, -2.8233e-01, 4.6708e-01, -4.8794e-01, 2.6776e-01, -5.8682e-02, 0.0),
    9: (-1.3945, 5.7357e-01, -1.4069e+00, 2.1245e+00, -2.0719e+00, 1.2281e+00, -3.7017e-01, 4.0851e-02),
    10: (-28.863, -3.7193e-02, -3.848e-01, 5.4272e-01, -4.4508e-01, 1.8376e-01, -3.1319e-02, 1.3027e-03),
    11: (-4.7617, -1.7404e-01, 9.104e-02, -4.0525e-02, 9.0448e-03, -1.7042e-04, -2.8559e-04, 3.5075e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656382B2/embodiment-5")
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
