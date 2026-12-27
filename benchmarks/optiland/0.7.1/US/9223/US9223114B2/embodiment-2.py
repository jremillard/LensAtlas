"""US9223114B2/embodiment-2: miniature camera lens, 5 elements, 2.33 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.33 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.104, None),  # 1: stop
    (1.395, 0.307, (1.565, 56)),
    (2.15, 0.157, None),
    (4.389, 0.329, (1.565, 56)),
    (9.672, 0.05, None),  # 5
    (2.309, 0.246, (1.65, 21.4)),
    (3.497, 0.355, None),
    (-1.124, 0.541, (1.565, 56)),
    (-0.604, 0.03, None),
    (2.238, 0.499, (1.65, 21.4)),  # 10
    (0.717, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.289, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.2159, -3.5348e-02, 2.1374e+00, -1.7216e+01, 6.3492e+01, -1.1854e+02, 8.5298e+01, 0.0),
    3: (-3.0932, -2.0596e-01, 2.5432e-01, -5.7272e+00, 1.7729e+01, -3.251e+01, 2.827e+01, 0.0),
    4: (-50.0, -1.0512e-01, -1.1107e+00, 2.9119e+00, -1.8631e+01, 4.8564e+01, -3.492e+01, 0.0),
    5: (-30.0, -8.6753e-01, -2.2685e+00, 2.7387e+01, -1.3962e+02, 3.8856e+02, -5.3039e+02, 2.782e+02),
    6: (-20.113, -8.3937e-01, 6.6236e-01, -3.5489e+00, 1.4556e+01, -1.5651e+01, 8.2552e-01, -1.3726e-01),
    7: (-9.3882, -1.4576e-01, -3.849e-01, 1.7632e+00, -3.4689e+00, 4.6578e+00, -3.8244e+00, 1.2242e+00),
    8: (-0.96253, 5.9688e-03, -5.6575e-01, 2.5774e+00, -3.181e+00, 1.4731e+00, 3.1662e-01, -4.8689e-01),
    9: (-1.7122, 2.106e-01, -1.3255e+00, 2.9934e+00, -4.1931e+00, 4.3472e+00, -2.5794e+00, 6.0631e-01),
    10: (-0.3386, -2.1018e-01, 1.5092e-01, -9.4103e-02, 3.8191e-02, -9.688e-03, 1.5363e-03, -1.4966e-04),
    11: (-6.0932, -8.083e-02, 4.4891e-02, -1.8409e-02, 3.6363e-03, -1.0283e-04, -7.7326e-05, 8.305e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9223114B2/embodiment-2")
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
