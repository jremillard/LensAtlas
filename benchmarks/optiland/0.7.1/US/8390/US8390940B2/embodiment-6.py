"""US8390940B2/embodiment-6: miniature camera lens, 6 elements, 2.7 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.7 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.16991, 0.456, (1.544, 55.9)),  # 1
    (75.5727, 0.02, None),
    (INF, 0.01, None),  # 3: stop
    (2.29299, 0.18, (1.65, 21.4)),
    (1.19871, 0.173, None),  # 5
    (21.568, 0.279, (1.544, 55.9)),
    (-6.6082, 0.113, None),
    (-31.1585, 0.242, (1.633, 23.4)),
    (7.1489, 0.211, None),
    (-4.2102, 0.484, (1.544, 55.9)),  # 10
    (-0.6714, 0.207, None),
    (-2.8591, 0.22, (1.544, 55.9)),
    (0.89358, 0.3, None),
    (INF, 0.242, (1.517, 64.2)),
    (INF, 0.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.430835, 4.31747e-02, 3.04722e-02, -8.45348e-02, 2.81894e-01, -3.57304e-01, 0.0, 0.0),
    2: (50.0, 1.04952e-01, -1.09247e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-16.3885, 3.92158e-02, 7.05671e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-4.55601, 9.46911e-02, 1.14332e-01, 6.32428e-01, -2.32978e+00, 3.98089e+00, 0.0, 0.0),
    6: (-85.9802, -7.26375e-02, -2.50995e-01, -8.5438e-04, -8.20425e-01, 3.92693e-01, 0.0, 0.0),
    7: (42.3073, -1.57851e-01, -2.4663e-01, 8.95339e-02, -6.48912e-01, -2.93592e-01, 0.0, 0.0),
    8: (50.0, -4.37978e-01, -2.58356e-01, 4.16538e-01, 1.73955e-01, -5.82489e-01, 0.0, 0.0),
    9: (-90.0, -2.28814e-01, -1.04095e-01, -4.93481e-03, 1.06772e-01, 1.19135e-01, 0.0, 0.0),
    10: (15.0218, -3.84874e-03, -1.22217e-01, 1.48942e+00, -5.45124e+00, 8.99912e+00, -7.6579e+00, 2.66959e+00),
    11: (-3.31632, -1.92393e-01, 4.08536e-02, 6.52749e-01, -6.1032e-01, -1.49034e-01, 3.66648e-01, -1.15623e-01),
    12: (-48.681, -5.18015e-01, 7.25294e-01, -6.37437e-01, 3.83382e-01, -1.46329e-01, 3.14405e-02, -2.89065e-03),
    13: (-9.05639, -3.09567e-01, 3.54311e-01, -3.16395e-01, 1.79595e-01, -6.4355e-02, 1.29315e-02, -1.09534e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8390940B2/embodiment-6")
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
