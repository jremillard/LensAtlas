"""US9726858B2/embodiment-4: miniature camera lens, 6 elements, 6.38 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.38 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.559, None),  # 1: stop
    (1.414, 0.841, (1.544, 55.9)),
    (-6.097, 0.058, None),
    (38.283, 0.274, (1.64, 23.3)),
    (2.278, 0.506, None),  # 5
    (-24.411, 0.24, (1.53, 55.8)),
    (3.81, 1.097, None),
    (-2.06, 0.27, (1.614, 25.6)),
    (-1.904, 0.268, None),
    (-7.118, 0.712, (1.634, 23.8)),  # 10
    (-9.851, 0.168, None),
    (-1.519, 0.25, (1.535, 55.7)),
    (-3.802, 0.25, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.194, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13133, 1.3169e-02, -9.3443e-03, 4.2152e-02, -5.1706e-02, 2.3322e-02, 0.0),
    3: (-25.133, -1.0013e-03, 1.0976e-01, -1.8963e-01, 1.8647e-01, -6.8709e-02, 0.0),
    4: (-90.0, -1.189e-01, 3.2327e-01, -3.5207e-01, 3.3698e-01, -1.6222e-01, 0.0),
    5: (1.3083, -1.0944e-01, 4.482e-01, -5.2139e-01, 1.0735e+00, -5.9598e-01, 0.0),
    6: (13.003, 1.0662e-01, 1.3532e-01, 2.0243e-02, 2.331e-02, -9.6274e-02, 0.0),
    7: (14.709, 1.2441e-01, 1.4936e-01, -2.8007e-01, 4.8632e-01, -3.9461e-01, 0.0),
    8: (-34.192, -3.7788e-02, 2.0221e-02, 2.8095e-04, -1.5557e-04, 1.2232e-03, 0.0),
    9: (-38.337, 3.4273e-02, 1.2377e-02, 3.5032e-03, -1.2182e-03, -6.184e-04, -2.9012e-04),
    10: (19.029, 6.4857e-02, -1.1021e-01, 8.3555e-02, -2.9892e-02, 5.5305e-03, 9.0034e-06),
    11: (25.433, -1.2481e-02, -1.2544e-01, 9.5064e-02, -3.6001e-02, 5.7438e-03, 0.0),
    12: (-34.196, -3.346e-01, 3.4229e-01, -1.7073e-01, 4.1094e-02, -3.8226e-03, 1.2674e-05),
    13: (-4.6231, -2.0434e-01, 2.616e-01, -1.3282e-01, 3.5989e-02, -5.3851e-03, 3.4624e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-4")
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
