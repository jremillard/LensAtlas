"""US10802251B2/embodiment-12: miniature camera lens, 5 elements, 8.65 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 8.65 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.546, 2.0, (1.545, 56)),  # 1
    (-4.119, -0.217, None),
    (INF, 0.321, None),  # 3: stop
    (-3.078, 1.304, (1.614, 26)),
    (8.274, 0.05, None),  # 5
    (2.831, 1.22, (1.671, 19.5)),
    (3.373, 0.795, None),
    (6.595, 0.6, (1.66, 20.4)),
    (18.218, 0.604, None),
    (-12.691, 0.439, (1.634, 23.8)),  # 10
    (14.927, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.21435, -3.162e-03, -1.6711e-03, 1.2859e-03, -6.3397e-04, 1.2955e-04, -9.8548e-06, 0.0),
    2: (-0.99258, 2.033e-02, -8.0036e-03, 2.6706e-03, -1.4268e-03, 5.2589e-04, -6.9911e-05, 0.0),
    4: (-1.8512, 5.5993e-02, -2.3826e-02, 8.0186e-03, -2.4872e-03, 6.9936e-04, -9.2935e-05, 0.0),
    5: (-3.3208, 4.699e-02, -5.6126e-02, 2.6919e-02, -4.4362e-03, -5.2903e-04, 1.4308e-04, 0.0),
    6: (-1.3741, -4.0028e-04, -3.7453e-02, 2.0918e-02, -3.7374e-03, -1.2608e-05, -3.5911e-06, 0.0),
    7: (1.7819, -3.7499e-02, -1.3682e-03, -1.0954e-03, 3.5321e-03, -1.0495e-03, 8.0461e-05, 0.0),
    8: (-4.5257, 8.4649e-03, -2.4388e-02, 1.0248e-02, -7.6217e-03, 4.2102e-03, -1.0016e-03, 8.3161e-05),
    9: (49.584, 2.9945e-02, -2.5098e-02, 9.0214e-03, -5.1686e-03, 2.2952e-03, -5.4276e-04, 5.0826e-05),
    10: (-28.068, -5.4627e-02, 8.8744e-03, -6.2e-03, 6.9647e-03, -4.0585e-03, 9.8782e-04, -8.1093e-05),
    11: (48.207, -6.594e-02, 1.6331e-02, -6.6149e-03, 3.2397e-03, -1.2014e-03, 2.3756e-04, -1.7884e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10802251B2/embodiment-12")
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
