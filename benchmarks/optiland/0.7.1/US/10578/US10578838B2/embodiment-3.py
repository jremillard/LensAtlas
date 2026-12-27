"""US10578838B2/embodiment-3: miniature camera lens, 5 elements, 5.09 mm, f/2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.09 / 2.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.412, None),  # 1: stop
    (1.299, 0.595, (1.545, 56)),
    (10.909, 0.131, None),
    (-4.422, 0.24, (1.66, 20.4)),
    (7.158, 0.251, None),  # 5
    (INF, 0.05, None),
    (4.145, 0.346, (1.66, 20.4)),
    (8.155, 0.345, None),
    (-4.735, 0.32, (1.566, 37.4)),
    (-5.018, 1.16, None),  # 10
    (-2.838, 0.507, (1.544, 56)),
    (48.293, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.24888, -1.7854e-03, 9.0477e-02, -1.8162e-01, 2.0064e-01, -7.5083e-02, 0.0, 0.0),
    3: (67.717, -5.8842e-02, 3.5532e-01, -9.7731e-01, 1.5763e+00, -1.1369e+00, 2.3577e-01, 0.0),
    4: (-85.763, -8.2806e-02, 7.6643e-01, -1.9153e+00, 2.9706e+00, -2.3229e+00, 6.365e-01, 0.0),
    5: (17.901, 1.3743e-03, 7.0075e-01, -1.8074e+00, 3.1985e+00, -2.6267e+00, 8.5388e-01, 0.0),
    7: (0.0, -2.5888e-01, 1.2362e-01, 2.1073e-01, -6.5245e-01, 1.1603e+00, -6.0458e-01, 0.0),
    8: (0.0, -2.7214e-01, 1.0374e-01, -1.211e-01, 4.4277e-01, -5.3289e-01, 3.3065e-01, 0.0),
    9: (0.0, -8.8031e-02, -2.8234e-01, 8.1445e-01, -1.5552e+00, 1.9108e+00, -1.3262e+00, 3.7491e-01),
    10: (-33.028, 6.6568e-03, -5.4051e-02, 1.796e-01, -1.8471e-01, 8.2081e-02, -1.5602e-02, 7.4938e-04),
    11: (-18.005, -1.4825e-01, 9.7568e-02, -4.1355e-02, 1.2748e-02, -2.5464e-03, 2.8555e-04, -1.3449e-05),
    12: (25.672, -1.3683e-01, 8.7379e-02, -4.1123e-02, 1.2336e-02, -2.3345e-03, 2.5005e-04, -1.1151e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10578838B2/embodiment-3")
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
