"""US8941933B2/embodiment-4: miniature camera lens, 4 elements, 1.92 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.92 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.114, None),  # 1: stop
    (0.833, 0.483, (1.565, 54)),
    (5.272, 0.243, None),
    (-1.171, 0.19, (1.65, 21.4)),
    (6.221, 0.03, None),  # 5
    (4.721, 0.312, (1.565, 54.5)),
    (-0.978, 0.03, None),
    (2.194, 0.557, (1.535, 55.7)),
    (0.859, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),  # 10
    (INF, 0.179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.36441, -7.0737e-02, -8.0265e-01, 3.8226e+00, -2.1392e+01, 3.6587e+01, -8.2236e+01, 0.0),
    3: (7.503, -3.4798e-01, -2.7351e+00, 1.1838e+01, -9.7736e+01, 1.8572e+02, 8.0622e+00, 0.0),
    4: (-20.0, -5.2413e+00, 3.438e+01, -2.5817e+02, 1.0851e+03, -1.9048e+03, 8.9157e+02, 0.0),
    5: (-19.994, -3.0079e+00, 6.5309e+00, -1.7232e+01, 5.8387e+01, -2.5285e+01, 1.8118e+01, 0.0),
    6: (-3.8139, 9.3631e-01, -2.1209e+01, 1.7023e+02, -8.1928e+02, 2.3464e+03, -3.6997e+03, 2.4556e+03),
    7: (-0.82617, -9.2621e-02, 5.4861e+00, -1.5237e+01, 1.9491e+01, -1.209e+01, 2.0476e+00, 1.9389e-01),
    8: (-6.5514, -2.4481e+00, 7.0769e+00, -1.1179e+01, 1.4208e+01, -1.598e+01, 1.1984e+01, -3.9355e+00),
    9: (-3.5494, -1.2572e+00, 3.0285e+00, -5.7043e+00, 7.2241e+00, -5.7505e+00, 2.5444e+00, -4.7015e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8941933B2/embodiment-4")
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
