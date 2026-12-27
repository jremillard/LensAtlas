"""US10495850B2/embodiment-7: miniature camera lens, 6 elements, 5.71 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.71 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.936, 0.6, (1.839, 23.9)),  # 1
    (3.744, 2.347, None),
    (5.449, 1.494, (1.694, 56.3)),
    (-6.132, 0.283, None),
    (INF, 0.152, None),  # 5: stop
    (5.156, 0.456, (1.566, 37.4)),
    (1.978, 0.234, None),
    (5.905, 1.784, (1.544, 56)),
    (-2.599, 0.04, None),
    (-40.373, 0.662, (1.614, 26)),  # 10
    (5.126, 1.13, None),
    (23.413, 0.566, (1.511, 56.8)),
    (3.034, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.47, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.30873, -1.6804e-04, -1.4685e-05, -4.7906e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.16272, 4.2417e-04, 5.6528e-05, -3.937e-06, 0.0, 0.0, 0.0, 0.0),
    3: (0.28456, 4.2158e-04, 1.3202e-04, -1.8558e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-11.583, 3.7081e-03, -1.1767e-03, 1.1151e-04, 0.0, 0.0, 0.0, 0.0),
    6: (0.49471, -3.9048e-02, 8.8996e-03, -2.474e-03, 0.0, 0.0, 0.0, 0.0),
    7: (-0.9981, -5.3644e-02, 2.0374e-02, -8.7488e-03, 3.1796e-03, -6.3838e-04, 0.0, 0.0),
    8: (-33.861, 2.6768e-02, -5.5869e-03, 4.5386e-04, 1.2372e-03, -3.6123e-04, 0.0, 0.0),
    9: (-1.1577, 9.9872e-03, -1.0687e-02, 3.9359e-03, -3.6139e-04, -1.0866e-04, 3.3408e-05, 0.0),
    10: (90.0, -2.2222e-02, -2.4762e-03, -1.2017e-03, 1.3156e-03, -3.2176e-04, 1.7599e-05, 0.0),
    11: (-0.35741, -3.0677e-02, 1.0154e-02, -5.086e-03, 1.9355e-03, -4.151e-04, 4.724e-05, -2.219e-06),
    12: (-87.421, -7.3375e-02, 2.1574e-02, -5.6926e-03, 1.1398e-03, -2.0568e-04, 2.8039e-05, -1.5613e-06),
    13: (-11.387, -3.5478e-02, 8.8542e-03, -1.7851e-03, 2.3035e-04, -1.9006e-05, 9.5408e-07, -2.2105e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10495850B2/embodiment-7")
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
