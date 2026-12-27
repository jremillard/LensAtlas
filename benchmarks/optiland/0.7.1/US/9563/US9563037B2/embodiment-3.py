"""US9563037B2/embodiment-3: miniature camera lens, 6 elements, 3.186 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.186 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01936, None),  # 1: stop
    (4.1405, 0.476616, (1.565, 58)),
    (-37.0774, 0.368259, None),
    (-3.52623, 0.23, (1.65, 21.4)),
    (-12.2793, 0.05, None),  # 5
    (2.83353, 0.689361, (1.565, 58)),
    (-11.0224, 0.127298, None),
    (-2.62991, 0.23, (1.55, 56.5)),
    (22.14586, 0.253844, None),
    (6.07414, 1.039422, (1.565, 54.5)),  # 10
    (-0.98434, 0.117452, None),
    (1.54088, 0.386301, (1.607, 26.6)),
    (0.57376, 0.8, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.376227, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-50.0, 5.12425e-02, -1.3171e-01, 1.21347e-01, -1.17023e-01, 0.0, 0.0),
    3: (-50.0, -6.80206e-02, -6.59791e-02, 1.4048e-02, -5.36309e-02, 0.0, 0.0),
    4: (-3.997909, 6.8079e-02, -2.15253e-01, 1.28203e-01, -9.17108e-02, 0.0, 0.0),
    5: (50.0, 3.10064e-02, -2.35005e-02, -1.5163e-02, 6.39847e-03, 0.0, 0.0),
    6: (-24.798388, -9.51439e-03, 5.87503e-03, -1.62406e-02, 4.46225e-03, 0.0, 0.0),
    7: (35.686052, -2.60881e-02, -1.21737e-03, -3.93618e-03, 1.14287e-03, 0.0, 0.0),
    8: (0.005386, 3.08719e-02, 9.2878e-03, 2.33988e-03, -1.6352e-03, 2.83954e-04, -8.68977e-05),
    9: (-23.84944, -3.99472e-02, 4.29032e-03, 4.67982e-03, -1.85631e-03, 0.0, 0.0),
    10: (-0.750204, 1.55747e-03, 3.52125e-03, -5.29972e-03, 4.34951e-04, 1.77414e-04, -1.09338e-05),
    11: (-3.592243, 2.66101e-02, -2.74139e-03, -2.49497e-03, -1.84987e-04, -1.13895e-03, 2.07978e-05),
    12: (-21.007768, -2.73471e-02, -3.37401e-03, -2.08039e-02, 8.81295e-03, 5.81595e-05, -1.92363e-06),
    13: (-3.754841, -2.74178e-02, -7.71512e-03, 3.81158e-03, -6.85832e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9563037B2/embodiment-3")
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
