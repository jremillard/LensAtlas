"""US8743483B2/embodiment-9: miniature camera lens, 6 elements, 3.56 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.56 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.134, None),  # 1: stop
    (1.56, 0.23, (1.634, 23.8)),
    (1.2, 0.1, None),
    (1.465, 0.599, (1.544, 55.9)),
    (-22.101, 0.29, None),  # 5
    (-3.796, 0.519, (1.543, 56.5)),
    (-3.828, 0.24, None),
    (4.719, 0.313, (1.65, 21.4)),
    (2.556, 0.34, None),
    (3.803, 0.449, (1.544, 55.9)),  # 10
    (-3.27, 0.05, None),
    (1.445, 0.32, (1.544, 55.9)),
    (0.707, 0.5, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.519, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.2614, -4.1748e-02, 3.5481e-03, -2.0047e-02, -5.6703e-02, 7.044e-02, -2.9895e-02),
    3: (-1.0972, -1.383e-01, 1.712e-02, 4.0577e-02, -1.6886e-01, 1.5849e-01, -3.7779e-02),
    4: (-1.8835, -3.1404e-02, 2.8344e-02, -8.5333e-02, 9.6217e-02, -1.5296e-02, 0.0),
    5: (40.0, -1.107e-01, 2.0014e-02, -1.6721e-01, 3.1016e-01, -1.0243e-01, 0.0),
    6: (3.9239, -1.2993e-01, -4.6181e-02, -8.5426e-02, 6.8963e-01, -5.87e-01, 1.4157e-01),
    7: (-85.628, -1.2997e-01, -1.4666e-01, 2.63e-01, -6.8447e-02, -2.2715e-03, -2.4207e-03),
    8: (-5.3575, -1.3104e-02, -2.1791e-01, 1.4591e-01, -4.8719e-02, 1.9492e-02, -1.0195e-02),
    9: (-20.0, 9.2254e-03, -1.2072e-01, 7.4135e-02, -1.7989e-02, 1.6787e-03, 5.6513e-05),
    10: (-31.529, 1.518e-01, -2.3249e-01, 1.0531e-01, -2.3569e-02, 2.2296e-03, 0.0),
    11: (-0.070211, 4.6027e-01, -5.4271e-01, 3.0182e-01, -8.5269e-02, 1.1326e-02, -5.224e-04),
    12: (-11.709, -1.331e-01, -5.2904e-02, 8.7809e-02, -3.4075e-02, 5.5371e-03, -3.2947e-04),
    13: (-4.2553, -1.7829e-01, 9.7661e-02, -3.1896e-02, 5.7743e-03, -5.2194e-04, 1.6949e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-9")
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
