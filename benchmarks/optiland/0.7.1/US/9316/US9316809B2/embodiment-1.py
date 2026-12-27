"""US9316809B2/embodiment-1: miniature camera lens, 4 elements, 1.97 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.97 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.159, None),  # 1: stop
    (0.75, 0.408, (1.544, 55.9)),
    (2.169, 0.154, None),
    (-2.612, 0.2, (1.64, 23.3)),
    (-2.708, 0.273, None),  # 5
    (-1.934, 0.2, (1.64, 23.3)),
    (-3.901, 0.03, None),
    (0.714, 0.327, (1.544, 55.9)),
    (0.644, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.212, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1513, 2.1559e-01, 2.7906e+00, -3.0003e+01, 1.7781e+02, -5.1385e+02, 5.3147e+02, 0.0),
    3: (-88.034, 1.0481e+00, -1.5824e+01, 1.5625e+02, -1.1705e+03, 4.4617e+03, -6.833e+03, 0.0),
    4: (-15.557, -5.2074e-01, -1.4289e+01, 1.8341e+02, -1.551e+03, 6.7866e+03, -1.1151e+04, 0.0),
    5: (-19.63, -8.0509e-02, -9.16e+00, 8.0957e+01, -4.0631e+02, 1.1906e+03, -1.0393e+03, 0.0),
    6: (-82.701, 1.8731e+00, -1.848e+01, 1.2379e+02, -6.8441e+02, 2.3085e+03, -4.2996e+03, 3.3215e+03),
    7: (-3.9456, 1.7226e-01, 4.804e+00, -3.6457e+01, 1.0829e+02, -1.7997e+02, 1.6462e+02, -6.3594e+01),
    8: (-10.543, -1.7679e+00, 4.1496e+00, -7.5147e+00, 1.1079e+01, -1.0597e+01, 5.5149e+00, -1.1819e+00),
    9: (-3.8582, -1.5882e+00, 4.1663e+00, -8.4526e+00, 1.0955e+01, -8.3515e+00, 3.3893e+00, -5.6217e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9316809B2/embodiment-1")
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
