"""US9411133B1/embodiment-1: miniature camera lens, 5 elements, 5.27 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.27 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.36, None),  # 1: stop
    (1.611, 0.787, (1.544, 55.9)),
    (-3.934, 0.036, None),
    (-11.749, 0.55, (1.639, 23.5)),
    (1.978, 0.45, None),  # 5
    (5.63, 0.27, (1.544, 55.9)),
    (9.982, 0.824, None),
    (-2.474, 0.286, (1.639, 23.5)),
    (-3.266, 0.108, None),
    (2.061, 0.41, (1.544, 55.9)),  # 10
    (1.587, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10636, -8.2211e-03, 2.9345e-02, -4.5207e-02, -3.5354e-02, 8.6537e-02, -4.1233e-02, 0.0),
    3: (-20.368, -5.384e-02, 1.4397e-01, -8.6767e-02, -2.1093e-02, 4.1858e-02, -1.9393e-02, 0.0),
    4: (-90.0, -1.1365e-01, 2.0677e-01, 3.3919e-02, -2.5367e-01, 1.9572e-01, -5.3417e-02, 0.0),
    5: (-8.7888, -6.4197e-02, 2.0498e-01, -2.5349e-01, 5.8293e-01, -6.384e-01, 2.525e-01, 0.0),
    6: (-90.0, -2.828e-01, 5.7291e-01, -1.7844e+00, 4.8988e+00, -6.5905e+00, 4.2515e+00, -1.0803e+00),
    7: (20.0, -1.6857e-01, 2.1729e-01, -1.4077e-01, 6.0583e-01, -6.2811e-01, 1.7957e-01, 0.0),
    8: (-58.523, -1.1095e-01, 1.4323e-01, -7.2109e-02, 3.5677e-02, -2.5259e-02, 1.0199e-02, -1.4712e-03),
    9: (0.016502, 3.1501e-02, -1.5481e-01, 2.8497e-01, -2.0155e-01, 6.9548e-02, -1.1628e-02, 7.3542e-04),
    10: (-15.701, -3.3843e-01, 9.6254e-02, 4.0344e-02, -2.4756e-02, 4.6145e-03, -3.7203e-04, 1.1138e-05),
    11: (-5.8505, -2.7939e-01, 1.5941e-01, -6.5206e-02, 1.9056e-02, -4.4807e-03, 8.3789e-04, -7.631e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9411133B1/embodiment-1")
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
