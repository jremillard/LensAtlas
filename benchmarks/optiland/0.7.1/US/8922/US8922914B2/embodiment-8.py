"""US8922914B2/embodiment-8: miniature camera lens, 4 elements, 2.34 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.34 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.377, 0.358, (1.544, 55.9)),  # 1
    (-26.027, 0.007, None),
    (INF, 0.244, None),  # 3: stop
    (-3.107, 0.314, (1.64, 23.3)),
    (3.542, 0.193, None),  # 5
    (-7.955, 0.578, (1.535, 55.7)),
    (-0.722, 0.134, None),
    (1.23, 0.3, (1.535, 55.7)),
    (0.566, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1525, -2.833e-02, -2.449e-01, 9.652e-01, -1.0354e+01, 2.7655e+01, -4.5869e+01, 0.0),
    2: (-1.0, -2.5519e-01, -6.2462e-02, -5.6721e+00, 2.3744e+01, -6.4717e+01, 7.6586e+01, 0.0),
    4: (-12.966, -8.2297e-01, -8.1215e-01, 2.5151e+00, -1.7323e+01, 2.9838e+01, 0.0, 0.0),
    5: (12.979, -3.2077e-01, -1.1334e+00, 4.0864e+00, -9.4086e+00, 9.0108e+00, 0.0, 0.0),
    6: (100.0, 5.0184e-01, -1.7101e+00, 4.8176e+00, -1.1247e+01, 1.975e+01, -2.1837e+01, 1.1903e+01),
    7: (-3.8739, -4.3765e-01, 8.7053e-01, -1.1327e+00, 1.066e+00, 4.9227e-01, -1.8683e+00, 1.4397e+00),
    8: (-5.9553, -6.9775e-01, 2.5441e-01, 1.1286e+00, -3.2014e+00, 3.94e+00, -2.7881e+00, 9.2284e-01),
    9: (-3.5522, -6.3808e-01, 8.382e-01, -9.4349e-01, 7.2488e-01, -3.8897e-01, 1.2183e-01, -1.5054e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8922914B2/embodiment-8")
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
