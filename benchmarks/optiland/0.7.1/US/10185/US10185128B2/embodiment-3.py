"""US10185128B2/embodiment-3: miniature camera lens, 5 elements, 2.95 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.95 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.271, None),  # 1: stop
    (1.327, 0.471, (1.545, 56.1)),
    (6.148, 0.038, None),
    (3.789, 0.22, (1.661, 20.3)),
    (2.534, 0.177, None),  # 5
    (INF, 0.184, None),
    (9.292, 0.27, (1.661, 20.3)),
    (4.421, 0.111, None),
    (-4.002, 0.89, (1.544, 56)),
    (-0.693, 0.035, None),  # 10
    (-196.834, 0.51, (1.544, 56)),
    (0.799, 0.6, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.0925, 1.8818e-01, 1.4868e-01, -1.0247e+00, 2.3997e+00, -2.5659e+00, 9.3838e-01, 0.0),
    3: (-55.006, -4.7514e-01, 2.0168e+00, -4.8765e+00, 7.9526e+00, -8.4976e+00, 4.1064e+00, 0.0),
    4: (-90.0, -4.1856e-01, 1.8144e+00, -3.7343e+00, 5.0303e+00, -4.9084e+00, 2.6712e+00, 0.0),
    5: (-6.0907, -2.3043e-01, 6.7545e-01, -7.2019e-01, -5.4141e-01, 1.603e+00, -6.6898e-01, 0.0),
    7: (19.479, -3.9434e-01, -8.3301e-01, 4.5125e+00, -1.3648e+01, 1.9134e+01, -9.6876e+00, 0.0),
    8: (-35.363, -1.7298e-01, -5.8564e-01, 2.0419e+00, -3.6174e+00, 3.4346e+00, -1.2139e+00, 0.0),
    9: (-58.18, 1.3071e-02, -4.3541e-01, 1.2213e+00, -1.4254e+00, 8.9031e-01, -2.5336e-01, 0.0),
    10: (-4.5474, -4.9155e-01, 1.0965e+00, -1.9598e+00, 2.2619e+00, -1.3832e+00, 4.1652e-01, -4.9482e-02),
    11: (89.999, -1.8683e-01, 1.8838e-02, 6.6165e-02, -3.2067e-02, 5.6765e-03, -3.6025e-04, -1.2978e-06),
    12: (-6.6282, -1.5137e-01, 9.8783e-02, -5.6492e-02, 2.1903e-02, -5.2975e-03, 7.0463e-04, -3.8602e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185128B2/embodiment-3")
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
