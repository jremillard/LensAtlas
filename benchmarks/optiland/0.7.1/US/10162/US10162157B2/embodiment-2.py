"""US10162157B2/embodiment-2: camera lens, 7 elements, 27.439 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 27.439 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.237, None),  # 1: stop
    (12.71550355, 5.401, (1.565, 58)),
    (39.38397213, 0.05, None),
    (9.96615671, 4.504, (1.565, 58)),
    (22.52024607, 0.397, None),  # 5
    (25.15689053, 1.042, (1.661, 20.4)),
    (7.376921867, 2.775, None),
    (7.010456919, 1.311, (1.514, 56.8)),
    (6.868711245, 3.899, None),
    (-52.24612554, 2.469, (1.661, 20.4)),  # 10
    (-10.24765664, 0.05, None),
    (-16.46230662, 1.502, (1.583, 30.2)),
    (201.3844149, 0.354, None),
    (-60.33682163, 2.393, (1.65, 21.4)),
    (-424.122783, 0.1, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 2.548, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.06838642, 1.005574e-06, -1.799939e-07, -1.322315e-10, -1.221323e-11),
    3: (-18.1319, -3.684068e-05, -7.219344e-08, 1.113901e-09, -1.661247e-12),
    4: (0.1189616, -8.707148e-05, -2.176949e-07, -3.488997e-09, 2.205674e-11),
    5: (3.229629, -8.743023e-05, 1.934756e-06, 7.66691e-09, -2.644296e-10),
    6: (0.5886526, -6.522702e-05, 7.679094e-07, 1.49582e-08, -2.286171e-10),
    7: (0.4337356, -6.318582e-05, -1.149427e-06, -7.985208e-08, -1.239937e-10),
    8: (-0.1033532, -9.46129e-04, -5.373326e-06, -3.212543e-08, -5.715255e-12),
    9: (-0.582018, -9.77037e-04, -1.14604e-05, 1.108083e-07, -4.81048e-09),
    10: (26.27258, -8.520678e-04, -2.086374e-05, -7.353836e-07, 2.233435e-08),
    11: (-1.918193, -4.961656e-04, -3.779103e-06, -1.965945e-08, 4.851268e-09),
    12: (2.846459, -1.440441e-04, 1.05078e-05, -4.417302e-09, -8.96448e-09),
    13: (-50.0, -4.881648e-05, -6.246898e-06, -4.825865e-08, 3.089499e-10),
    14: (47.36034, -1.717491e-04, -1.812971e-06, 5.743826e-08, 2.303254e-11),
    15: (50.0, -8.231995e-04, 4.46144e-07, 6.309398e-08, -1.309448e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162157B2/embodiment-2")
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
