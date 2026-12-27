"""US8717688B2/embodiment-7: miniature camera lens, 5 elements, 3.83 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.168, None),  # 1: stop
    (1.43, 0.46, (1.544, 55.9)),
    (9.017, 0.197, None),
    (-6.158, 0.24, (1.65, 21.4)),
    (12.242, 0.203, None),  # 5
    (4.553, 0.309, (1.544, 55.9)),
    (-12.865, 0.417, None),
    (-0.858, 0.28, (1.64, 23.3)),
    (-1.055, 0.185, None),
    (3.183, 1.147, (1.544, 55.9)),  # 10
    (1.908, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28936, -9.4428e-03, -2.4978e-02, -7.7153e-02, 1.2004e-02, -1.6877e-01, 5.3287e-03, 0.0),
    3: (16.878, -1.0702e-01, -9.1052e-02, 6.0329e-03, -7.4998e-02, 4.0261e-02, -8.4396e-03, 0.0),
    4: (-90.0, -1.7763e-01, 3.892e-01, -3.0031e-01, 2.8018e-01, -1.2877e-03, -6.1579e-02, 0.0),
    5: (20.0, -1.7983e-01, 4.7494e-01, -2.3493e-01, 1.7529e-01, -1.7437e-03, 4.73e-03, 0.0),
    6: (-90.0, -1.8546e-01, -1.867e-01, 2.2325e-01, 9.4372e-02, -2.2848e-01, 3.0548e-01, -1.549e-01),
    7: (20.0, -8.9055e-02, -1.9336e-01, 1.6067e-01, 5.1401e-02, -2.0814e-02, -5.4484e-03, 0.0),
    8: (-2.4571, 1.1286e-01, -4.1278e-01, 4.4351e-01, -1.5593e-01, -2.1719e-02, 6.8481e-04, -3.3503e-03),
    9: (-0.60775, 1.739e-01, -1.1395e-01, 5.1313e-02, 5.4032e-02, -2.496e-02, -2.6943e-02, 1.5227e-02),
    10: (-43.806, -1.4602e-01, 4.5465e-02, -1.5645e-02, 2.7496e-03, 8.6615e-04, -5.5623e-05, -5.2443e-05),
    11: (-10.108, -5.821e-02, 1.9339e-02, -6.5404e-03, 1.3437e-03, -1.5334e-04, 7.1688e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717688B2/embodiment-7")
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
