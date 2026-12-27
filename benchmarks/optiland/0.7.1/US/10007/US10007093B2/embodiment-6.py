"""US10007093B2/embodiment-6: miniature camera lens, 6 elements, 3.55 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.55 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.248, None),  # 1: stop
    (1.786, 0.437, (1.544, 55.9)),
    (3.377, 0.239, None),
    (3.717, 0.25, (1.66, 20.4)),
    (2.236, 0.05, None),  # 5
    (3.911, 0.891, (1.544, 55.9)),
    (-5.918, 0.234, None),
    (-3.856, 0.35, (1.544, 55.9)),
    (-1.577, 0.05, None),
    (7.342, 0.4, (1.639, 23.5)),  # 10
    (5.294, 0.55, None),
    (-3.937, 0.5, (1.544, 55.9)),
    (2.671, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.19, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.86744, 1.6296e-02, 1.0704e-02, 4.2208e-04, 1.2134e-03),
    3: (1.0, -4.4842e-02, 1.0621e-02, -6.9362e-03, -8.3038e-03),
    4: (-1.0, -2.0404e-01, 7.1462e-02, -5.9552e-02, 1.2243e-02),
    5: (-3.659, -1.3732e-01, 6.7485e-02, -2.6286e-02, 1.2488e-02),
    6: (-24.112, 2.1621e-02, -3.3823e-02, 1.6099e-02, -2.0231e-04),
    7: (-47.851, -6.5314e-02, -4.7417e-02, 1.169e-02, 1.08e-03),
    8: (7.4884, 5.6414e-02, -4.1564e-02, 1.6029e-02, -2.1909e-03),
    9: (-7.9776, -9.6645e-02, 1.2165e-01, -4.481e-02, 5.1512e-03),
    10: (-47.178, -2.8223e-02, -3.1882e-02, 1.3335e-02, -4.3825e-03),
    11: (-1.0, -4.6854e-02, -1.6954e-02, 4.7055e-03, -3.4456e-04),
    12: (-7.9079, -6.9972e-02, -3.0491e-02, 1.7895e-02, -1.99e-03),
    13: (-1.125, -8.7959e-02, 1.8737e-02, -2.0595e-03, 8.7784e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007093B2/embodiment-6")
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
