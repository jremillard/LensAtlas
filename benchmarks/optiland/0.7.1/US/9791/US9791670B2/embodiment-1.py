"""US9791670B2/embodiment-1: wide-angle lens, 6 elements, 1 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.018, 0.255, (1.544, 55.9)),  # 1
    (0.553, 0.425, None),
    (0.995, 0.3, (1.633, 23.4)),
    (0.84, 0.256, None),
    (INF, -0.026, None),  # 5: stop
    (2.263, 0.472, (1.514, 56.8)),
    (-1.188, 0.104, None),
    (2.44, 0.64, (1.544, 55.9)),
    (-0.623, 0.095, None),
    (-0.645, 0.255, (1.633, 23.4)),  # 10
    (1.166, 0.082, None),
    (0.564, 0.636, (1.544, 55.9)),
    (83.034, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.049227, 3.1658e-01, -8.1019e-01, 7.8938e-01, -3.5874e-01, 6.3971e-02, 0.0, 0.0),
    2: (-0.73854, 4.467e-01, -2.2742e-01, -1.1679e+01, 2.8169e+01, -1.8875e+01, 0.0, 0.0),
    3: (0.24401, -1.1812e-02, 1.2351e+00, -1.6029e+01, 5.9385e+01, -7.2674e+01, 0.0, 0.0),
    4: (-2.6108, 1.5348e+00, 4.4101e+00, -4.4695e+01, 4.702e+02, -9.6417e+02, 0.0, 0.0),
    6: (8.8144, 2.4989e-02, -5.5532e-01, 6.8535e+00, -1.9666e+01, 0.0, 0.0, 0.0),
    7: (-3.0299, -1.263e+00, 2.0216e+00, -1.0459e+01, 2.0715e+01, 0.0, 0.0, 0.0),
    8: (0.39565, -5.359e-01, 7.9918e-01, -1.4788e+00, -3.2925e+00, 0.0, 0.0, 0.0),
    9: (-0.89787, 2.7958e+00, -1.6443e+01, 4.8331e+01, -7.5388e+01, 4.7744e+01, 0.0, 0.0),
    10: (-0.84168, 3.7728e+00, -2.4033e+01, 7.6076e+01, -1.5158e+02, 1.7735e+02, -8.7128e+01, 0.0),
    11: (-36.612, -8.3013e-02, -3.6156e-01, 7.2435e-01, -6.6294e-01, 3.9845e-01, -1.1724e-01, 3.3656e-03),
    12: (-6.5044, -7.6512e-02, 2.911e-01, -7.4546e-01, 7.8278e-01, -3.8651e-01, 7.3004e-02, 0.0),
    13: (30.359, 3.6772e-01, -4.8043e-01, 2.2581e-01, -4.5073e-02, 2.1856e-02, -1.602e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791670B2/embodiment-1")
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
