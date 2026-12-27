"""US8451545B2/embodiment-5: miniature camera lens, 5 elements, 4.42 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.42 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.02048, 0.582, (1.535, 56.3)),  # 1
    (-15.3846, 0.102, None),
    (INF, -0.002, None),  # 3: stop
    (5.6956, 0.25, (1.634, 23.8)),
    (2.41272, 0.583, None),  # 5
    (9.99, 0.462, (1.634, 23.8)),
    (7.4999, 0.466, None),
    (-16.5353, 0.852, (1.535, 56.3)),
    (-0.80983, 0.21, None),
    (-1.58154, 0.282, (1.535, 56.3)),  # 10
    (1.49936, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.719, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.74067, -1.98576e-02, 1.21634e-03, 3.83343e-02, -7.59112e-02, 1.57766e-02, 3.22873e-02),
    2: (-50.0, -4.93972e-02, 1.05901e-01, 1.46884e-01, -3.06051e-01, -4.48936e-01, 8.52567e-01),
    4: (9.98154, -1.97437e-01, 3.43247e-01, -1.66052e-01, -3.66354e-01, 4.29155e-01, -1.13058e-02),
    5: (2.28059, -2.07642e-01, 2.31853e-01, -2.27701e-01, 7.82506e-02, -2.15686e-02, 2.9964e-02),
    6: (-20.0, -8.69032e-02, 5.67844e-04, 4.69084e-02, -4.08987e-02, 1.51424e-02, -4.6046e-03),
    7: (16.9325, -8.08105e-02, 2.16401e-02, -4.65644e-03, 1.14028e-02, -2.90845e-03, 5.57775e-05),
    8: (-22.1184, -7.26724e-02, 2.91603e-02, -1.78301e-02, 1.15181e-03, 1.31575e-03, 2.11885e-04),
    9: (-3.85555, -7.3042e-02, 3.85631e-02, -1.1084e-02, 8.92508e-04, 4.31774e-04, -6.09681e-05),
    10: (-15.0109, -3.56401e-02, 3.39638e-03, 1.76931e-03, -2.08588e-04, 8.51982e-06, -2.28474e-06),
    11: (-14.5461, -4.05237e-02, 5.53437e-03, -8.43406e-04, 2.36937e-05, 5.98748e-06, 2.55234e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8451545B2/embodiment-5")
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
