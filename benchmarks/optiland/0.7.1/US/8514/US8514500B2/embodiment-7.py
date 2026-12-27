"""US8514500B2/embodiment-7: miniature camera lens, 5 elements, 4.22 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.22 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.171, None),  # 1: stop
    (1.47074, 0.529, (1.544, 55.9)),
    (10.7878, 0.086, None),
    (5.8085, 0.25, (1.633, 23.4)),
    (2.75497, 0.867, None),  # 5
    (-0.62184, 0.25, (1.607, 26.6)),
    (-0.7228, 0.05, None),
    (1.81258, 0.538, (1.607, 26.6)),
    (1.25513, 0.21, None),
    (4.8336, 0.961, (1.544, 55.9)),  # 10
    (-16.0514, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.971908, 1.53409e-02, -3.76255e-02, -2.26692e-02, -1.21122e-01, 1.50059e-01, -3.14268e-01, 1.3217e-01),
    3: (-30.0, -2.06785e-01, 2.99966e-02, 1.73427e-03, -8.52723e-02, 2.79397e-02, -6.0368e-04, -3.15113e-02),
    4: (-30.0, -1.27517e-01, 1.66972e-01, 4.86869e-02, -9.31641e-02, 7.42927e-02, 1.17166e-01, -1.12348e-01),
    5: (-12.6973, 1.16095e-01, 7.78638e-02, 1.75535e-01, -2.93899e-01, 2.185e-01, 1.37678e-01, -9.75434e-02),
    6: (-3.11005, -5.65228e-01, 4.19365e-01, 3.82699e-02, -1.3821e-01, -2.17898e-01, 6.07905e-01, -4.80018e-01),
    7: (-1.81209, -1.26575e-01, -4.90818e-02, 1.3168e-01, 8.90732e-02, -6.66118e-02, -6.80577e-02, 4.10189e-02),
    8: (-23.3857, -7.14339e-02, 3.42945e-02, -1.38232e-02, 7.78164e-04, 4.34538e-04, -2.81959e-05, 0.0),
    9: (-9.34105, -6.01583e-02, 2.35845e-02, -7.38674e-03, 9.53477e-04, 3.27806e-05, -1.4137e-05, 0.0),
    10: (-1.0, -4.51513e-02, 7.97086e-03, -1.90417e-04, -6.36456e-05, 2.10497e-06, 0.0, 0.0),
    11: (-1.0, -8.83935e-03, -3.17886e-03, 5.08075e-04, 2.70302e-06, -2.47236e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8514500B2/embodiment-7")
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
