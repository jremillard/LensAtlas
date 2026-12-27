"""US10175454B2/embodiment-8: wide-angle lens, 6 elements, 2.06 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.06 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.0, (1.545, 56)),  # 1
    (4.114, 4.244, None),
    (-6.188, 2.998, (1.603, 28.5)),
    (-4.214, 1.356, None),
    (-123.132, 2.57, (1.534, 55.9)),  # 5
    (-3.05, 0.036, None),
    (INF, 0.014, None),  # 7: stop
    (5.953, 0.463, (1.66, 20.4)),
    (2.11, 0.126, None),
    (3.33, 1.289, (1.511, 56.8)),  # 10
    (-2.772, 1.589, None),
    (-18.209, 0.66, (1.642, 22.5)),
    (3.41, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.318, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.2285e-04, -8.5357e-07, 4.0014e-08, -8.7716e-10, 9.3818e-12, -5.327e-14, 1.3694e-16),
    2: (0.063228, -3.6603e-04, -1.3636e-05, 4.569e-07, -5.774e-07, 6.7356e-08, -3.7706e-09, 9.1736e-11),
    3: (-1.4438, -8.9834e-05, -1.0094e-04, 5.2379e-06, -4.4783e-08, -1.2795e-09, 0.0, 0.0),
    4: (-5.303, -1.8594e-03, 3.9141e-07, 5.4887e-06, -2.9029e-07, 6.6786e-09, 0.0, 0.0),
    5: (-60.967, 3.035e-03, -2.681e-03, 5.2012e-04, -5.5085e-05, 0.0, 0.0, 0.0),
    6: (-18.976, -4.1868e-02, 2.6338e-02, -1.867e-02, 8.1293e-03, -1.6439e-03, 7.7638e-05, 0.0),
    8: (-86.504, -1.0368e-02, -2.8524e-02, 1.6609e-02, -7.8743e-03, 1.2864e-03, 0.0, 0.0),
    9: (-3.9405, -7.2989e-02, 6.7755e-02, -5.1059e-02, 2.1444e-02, -5.5859e-03, 6.476e-04, 0.0),
    10: (2.5846, -3.5671e-02, 3.9026e-02, -2.855e-02, 1.5253e-02, -5.9481e-03, 1.3935e-03, -1.3724e-04),
    11: (-5.9429, -3.9517e-02, 1.8505e-02, -1.1547e-02, 9.9777e-03, -4.5391e-03, 1.3704e-03, -1.6007e-04),
    12: (-41.228, -1.1534e-01, 3.7559e-02, -1.988e-02, 8.6809e-03, -2.5098e-03, 4.1074e-04, -2.7093e-05),
    13: (-17.884, -5.5881e-02, 1.7326e-02, -5.1881e-03, 1.0428e-03, -1.3195e-04, 9.5945e-06, -2.8593e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10175454B2/embodiment-8")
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
