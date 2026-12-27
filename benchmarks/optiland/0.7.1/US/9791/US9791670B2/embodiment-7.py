"""US9791670B2/embodiment-7: wide-angle lens, 6 elements, 1.29 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.29 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.053, 0.419, (1.639, 23.5)),  # 1
    (0.523, 0.645, None),
    (0.954, 0.372, (1.639, 23.5)),
    (1.092, 0.179, None),
    (INF, 0.015, None),  # 5: stop
    (-24.558, 0.388, (1.544, 55.9)),
    (-0.906, 0.03, None),
    (64.598, 0.627, (1.544, 55.9)),
    (-0.836, 0.088, None),
    (-0.8, 0.255, (1.639, 23.5)),  # 10
    (64.792, 0.234, None),
    (0.866, 0.508, (1.544, 55.9)),
    (6.981, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.165, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.79961, 2.6704e-01, -3.2493e-01, 1.0129e-01, -3.8568e-03, 2.4739e-04, 0.0, 0.0),
    2: (-0.92372, 1.0873e+00, -2.7674e+00, 4.0804e+00, -4.7303e+00, 2.1348e+00, 0.0, 0.0),
    3: (-0.46981, 1.8226e-01, -3.286e-01, 1.8865e+00, -2.4587e+00, -8.24e+00, 0.0, 0.0),
    4: (-2.0572, 7.4636e-01, 2.9591e+00, -9.2903e+00, 6.0727e+01, 4.6348e-11, 0.0, 0.0),
    6: (90.0, -1.9195e-01, 4.1991e-01, -8.4388e+00, 6.1832e+01, 5.9171e-10, 0.0, 0.0),
    7: (-3.019, -8.2824e-01, 1.7562e+00, -1.5303e+01, 2.9506e+01, 1.0882e-09, 0.0, 0.0),
    8: (-90.0, -8.8337e-02, 7.7324e-01, -5.8411e+00, 8.14e+00, -4.1564e-09, 0.0, 0.0),
    9: (-0.20058, 5.8338e-01, -4.6822e+00, 1.5718e+01, -2.7369e+01, 1.9704e+01, 0.0, 0.0),
    10: (-0.1641, 6.6686e-01, -2.4441e+00, 3.9527e+00, -7.9834e-01, -1.2242e-08, 0.0, 0.0),
    11: (-10.507, -9.5887e-01, 3.8936e+00, -9.1121e+00, 1.2486e+01, -8.9961e+00, 2.6433e+00, 0.0),
    12: (-8.7735, 3.3671e-01, -2.0298e+00, 3.6087e+00, -3.4418e+00, 1.6617e+00, -3.1052e-01, 0.0),
    13: (4.1138, 1.0091e+00, -2.9874e+00, 4.2223e+00, -3.567e+00, 1.7981e+00, -5.0383e-01, 6.0912e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9791670B2/embodiment-7")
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
