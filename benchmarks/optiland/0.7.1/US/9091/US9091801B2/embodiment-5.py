"""US9091801B2/embodiment-5: miniature camera lens, 5 elements, 3.92 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.92 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.832, 0.387, (1.544, 55.9)),  # 1
    (-36.094, -0.06, None),
    (INF, 0.161, None),  # 3: stop
    (-2.418, 0.368, (1.64, 23.3)),
    (-2.1, 0.1, None),  # 5
    (4.53, 0.265, (1.65, 21.4)),
    (1.951, 0.596, None),
    (2.699, 0.428, (1.53, 55.8)),
    (2.88, 0.63, None),
    (1.83, 0.7, (1.535, 55.7)),  # 10
    (1.379, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.1014, -1.1004e-02, 3.7853e-02, -4.3381e-01, 6.0634e-01, -4.5272e-01, -2.9834e-02),
    2: (-1.0, -2.2755e-01, -6.7086e-02, 9.3609e-01, -1.902e+00, 1.3292e+00, -2.6657e-01),
    4: (6.8431, -4.1998e-02, 4.1685e-01, 2.3565e-01, -1.3776e+00, 1.3281e+00, 0.0),
    5: (-0.39023, 1.9485e-01, 1.0949e-01, -4.3573e-01, 1.778e-01, 7.0013e-02, 0.0),
    6: (8.9079, 3.8034e-02, 6.6605e-03, -2.6444e-01, 2.7375e-01, -6.2446e-02, 0.0),
    7: (-8.6399, 1.8476e-03, 1.0134e-01, -1.0977e-01, -3.8237e-02, 1.8304e-01, -8.0437e-02),
    8: (-1.0, -8.9555e-02, 7.9781e-02, -7.5825e-02, 4.6667e-02, -2.3305e-02, 4.9806e-03),
    9: (0.78322, -1.5621e-01, 1.2974e-01, -6.1108e-02, 9.4121e-03, 9.3642e-04, -3.2235e-04),
    10: (-0.61912, -2.2396e-01, 2.0621e-02, 1.3768e-02, -3.157e-03, -6.0699e-05, 3.9009e-05),
    11: (-0.83543, -2.0848e-01, 6.493e-02, -1.8261e-02, 3.4026e-03, -3.5848e-04, 1.5405e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9091801B2/embodiment-5")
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
