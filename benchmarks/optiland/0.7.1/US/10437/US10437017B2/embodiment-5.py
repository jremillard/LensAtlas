"""US10437017B2/embodiment-5: miniature camera lens, 5 elements, 4.94 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.94 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.364, None),  # 1: stop
    (1.385, 0.7, (1.544, 56)),
    (12.839, 0.138, None),
    (17.448, 0.23, (1.642, 22.5)),
    (2.833, 0.367, None),  # 5
    (-5.653, 0.478, (1.66, 20.4)),
    (-6.027, 0.735, None),
    (2.552, 0.454, (1.511, 56.8)),
    (1.773, 0.392, None),
    (8.391, 0.712, (1.639, 23.3)),  # 10
    (5.376, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.48992, 2.4596e-02, 2.0123e-02, -4.5871e-03, 1.4505e-02, -1.9147e-03, 0.0, 0.0),
    3: (-34.402, -1.7225e-03, 1.077e-01, -1.5384e-01, 1.5279e-01, -9.6891e-02, 0.0, 0.0),
    4: (-76.086, -4.1293e-02, 3.0658e-01, -4.6499e-01, 4.1803e-01, -2.3246e-01, 0.0, 0.0),
    5: (-11.262, 6.6713e-03, 4.1832e-01, -1.0017e+00, 2.03e+00, -2.1965e+00, 1.006e+00, 0.0),
    6: (-51.435, -2.0423e-01, 1.7849e-01, -2.1913e-01, 5.1377e-01, -4.7872e-01, 1.4821e-01, 0.0),
    7: (10.899, -1.4029e-01, 2.2038e-01, -3.06e-01, 4.1052e-01, -2.4813e-01, 5.3857e-02, 0.0),
    8: (0.12481, -2.6037e-01, 1.101e-01, -9.0493e-02, 6.7109e-02, -2.5802e-02, 4.89e-03, -3.6962e-04),
    9: (-7.8553, -1.0742e-01, 9.7588e-03, 6.0292e-03, -4.7586e-03, 2.229e-03, -5.5885e-04, 5.2124e-05),
    10: (-99.871, -9.9579e-02, 4.6666e-02, -1.353e-02, 2.4387e-03, -2.0141e-04, -9.755e-06, 2.0648e-06),
    11: (-54.624, -6.7912e-02, 1.5948e-02, 3.0632e-03, -2.8415e-03, 7.0872e-04, -8.0809e-05, 3.5994e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437017B2/embodiment-5")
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
