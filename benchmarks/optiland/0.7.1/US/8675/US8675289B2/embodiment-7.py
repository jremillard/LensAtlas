"""US8675289B2/embodiment-7: miniature camera lens, 5 elements, 2.9 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.9 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.74236, 0.386, (1.569, 71.3)),  # 1
    (-21.2766, 0.009, None),
    (INF, 0.207, None),  # 3: stop
    (-19.2308, 0.25, (1.64, 23.3)),
    (2.5193, 0.098, None),  # 5
    (9.6596, 0.473, (1.544, 55.9)),
    (-1.31184, 0.369, None),
    (-0.65205, 0.27, (1.64, 23.3)),
    (-0.80501, 0.201, None),
    (2.08289, 0.637, (1.535, 56.3)),  # 10
    (0.97706, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.804838, -2.15674e-02, 4.32428e-02, -4.41256e-01, 9.73009e-01, -1.62197e+00, 4.71925e-01, 0.0),
    2: (-26.0, -9.9055e-02, 7.13636e-02, -3.8149e-01, 6.09876e-02, -2.06564e+00, 4.9954e+00, 0.0),
    4: (-1.0, -3.82036e-01, 6.74312e-01, -1.79733e+00, 1.2306e+00, 2.11848e-01, -1.1894e+00, 0.0),
    5: (-30.0, -2.89257e-01, 3.70833e-01, -6.3563e-01, -1.65357e-01, -6.36863e-03, 8.98268e-01, 0.0),
    6: (-30.0, -3.0312e-01, 4.70795e-02, 6.20969e-01, -2.57158e-01, -1.60116e+00, 3.08438e+00, -1.47116e+00),
    7: (0.828413, 5.58115e-02, -4.13017e-02, 1.18693e-01, 6.9296e-01, -5.14586e-01, 6.36891e-02, 0.0),
    8: (-2.47905, 1.32276e-01, -7.62146e-01, 1.35745e+00, -1.20096e+00, 2.05961e-01, 4.09716e-01, -4.66848e-01),
    9: (-0.721723, 4.33944e-01, -3.83703e-01, 1.23731e-01, 2.17578e-01, -1.15484e-01, -1.54439e-01, 1.24575e-01),
    10: (-29.969, -2.80575e-01, 8.71978e-02, -4.74453e-02, 1.35489e-02, 5.19158e-03, -8.87857e-04, -1.58957e-04),
    11: (-7.15911, -1.13394e-01, 4.94929e-02, -2.22615e-02, 5.7569e-03, -9.08236e-04, 7.23691e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8675289B2/embodiment-7")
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
