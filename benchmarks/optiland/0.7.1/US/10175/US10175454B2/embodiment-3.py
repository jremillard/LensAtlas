"""US10175454B2/embodiment-3: miniature camera lens, 6 elements, 2.08 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.08 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.284, 2.45, (1.804, 46.6)),  # 1
    (4.463, 4.873, None),
    (-5.906, 2.976, (1.614, 26)),
    (-4.196, 1.187, None),
    (10.282, 2.519, (1.544, 56)),  # 5
    (-2.81, -0.098, None),
    (INF, 0.296, None),  # 7: stop
    (18.607, 0.45, (1.661, 20.3)),
    (2.214, 0.157, None),
    (3.777, 1.481, (1.544, 56)),  # 10
    (-2.746, 1.159, None),
    (33.588, 0.6, (1.642, 22.5)),
    (2.653, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.418, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-4.8709, -4.0867e-04, -1.1601e-04, 5.319e-06, -1.6547e-08, -1.2795e-09, 0.0, 0.0),
    4: (-6.5747, -1.5888e-03, -1.8703e-05, 6.2157e-06, -3.109e-07, 6.6786e-09, 0.0, 0.0),
    5: (-20.868, 8.4982e-03, -3.4039e-03, 5.6649e-04, -6.6654e-05, 0.0, 0.0, 0.0),
    6: (-20.448, -3.4281e-02, 2.5412e-02, -1.9514e-02, 8.4644e-03, -1.6439e-03, 7.7638e-05, 0.0),
    8: (73.377, -1.5568e-03, -2.5511e-02, 1.4269e-02, -6.9753e-03, 1.2864e-03, 0.0, 0.0),
    9: (-2.7815, -7.3535e-02, 6.978e-02, -4.9217e-02, 2.1134e-02, -5.5859e-03, 6.476e-04, 0.0),
    10: (1.516, -5.0187e-02, 4.4649e-02, -2.7201e-02, 1.4724e-02, -5.9481e-03, 1.3935e-03, -1.3724e-04),
    11: (-6.6551, -5.0873e-02, 1.9916e-02, -1.1409e-02, 8.8402e-03, -4.5391e-03, 1.3704e-03, -1.6007e-04),
    12: (99.0, -1.38e-01, 4.483e-02, -1.925e-02, 8.4934e-03, -2.5098e-03, 4.1074e-04, -2.7093e-05),
    13: (-11.468, -6.3132e-02, 1.9403e-02, -5.2909e-03, 1.0358e-03, -1.3195e-04, 9.5945e-06, -2.8593e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175454B2/embodiment-3")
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
