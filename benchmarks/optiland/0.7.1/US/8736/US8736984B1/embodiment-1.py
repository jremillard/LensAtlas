"""US8736984B1/embodiment-1: miniature camera lens, 5 elements, 2.2 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.2 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.113, None),  # 1: stop
    (1.101, 0.478, (1.544, 55.9)),
    (3.121, 0.083, None),
    (1.864, 0.24, (1.64, 23.3)),
    (1.515, 0.216, None),  # 5
    (-2.71, 0.407, (1.544, 55.9)),
    (-0.533, 0.05, None),
    (-0.505, 0.23, (1.64, 23.3)),
    (-0.691, 0.035, None),
    (1.27, 0.314, (1.544, 55.9)),  # 10
    (0.526, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.068185, -3.4942e-02, 1.5608e-01, -1.8348e+00, 6.6883e+00, -1.2813e+01, -1.4193e+00, 0.0),
    3: (-11.071, -7.1038e-01, -1.8705e-01, -4.302e-01, -2.5792e+00, 5.9571e+00, -1.0239e+01, 0.0),
    4: (1.1437, -1.1115e+00, -1.2533e+00, 7.1371e-01, -2.801e+00, 1.4036e+01, -1.7379e+01, 0.0),
    5: (-3.5935, -2.7888e-01, -8.3379e-01, 5.1713e-01, 1.1645e+01, -4.1108e+01, 3.137e+01, 0.0),
    6: (9.6653, -1.8867e-01, -8.4245e-01, 7.0788e+00, -6.1104e+00, -1.558e+01, 3.826e+01, -5.5416e+01),
    7: (-2.4832, -7.4586e-02, -8.8073e-01, 3.4875e+00, -3.9241e+00, 6.425e+00, -3.4349e+00, 0.0),
    8: (-4.2013, 5.4092e-01, -1.0471e+00, 4.4973e+00, -1.7842e+01, 3.6768e+01, -4.053e+01, 1.8901e+01),
    9: (-7.0608, -1.7113e-01, 1.7708e+00, -5.3102e+00, 8.9472e+00, -8.2463e+00, 3.7361e+00, -6.5689e-01),
    10: (-10.985, -1.4831e+00, 3.912e+00, -7.8928e+00, 1.0971e+01, -8.9551e+00, 3.8499e+00, -6.7661e-01),
    11: (-5.3251, -7.0198e-01, 1.3104e+00, -2.0019e+00, 2.0475e+00, -1.3225e+00, 4.8229e-01, -7.4214e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736984B1/embodiment-1")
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
