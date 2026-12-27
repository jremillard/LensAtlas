"""US10466444B2/embodiment-5: miniature camera lens, 6 elements, 7.5 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.5 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.828, None),  # 1: stop
    (2.077, 0.832, (1.545, 56.1)),
    (11.16, 0.04, None),
    (5.051, 0.22, (1.669, 19.5)),
    (2.582, 0.498, None),  # 5
    (INF, -0.458, None),
    (2.498, 0.645, (1.544, 56)),
    (4.931, 1.117, None),
    (20.758, 0.235, (1.566, 37.4)),
    (2.339, 0.372, None),  # 10
    (INF, 1.142, None),
    (-4.653, 0.611, (1.669, 19.5)),
    (-2.431, 0.061, None),
    (-1.945, 0.25, (1.544, 56)),
    (-3.717, 0.3, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.24609, -6.1361e-03, 3.8756e-03, -8.9404e-04, -1.3984e-03, 9.9494e-04, -2.254e-04, 0.0),
    3: (25.392, 2.9123e-02, 3.2669e-02, -6.2505e-02, 4.6323e-02, -1.5439e-02, 1.9005e-03, 0.0),
    4: (-95.977, 1.0517e-01, -1.0071e-01, 4.32e-02, -2.4468e-04, -4.2025e-03, 7.6092e-04, 0.0),
    5: (-26.133, 1.8151e-01, -1.3319e-01, -7.3565e-03, 8.2786e-02, -4.432e-02, 7.1809e-03, 0.0),
    7: (-12.106, 9.6018e-02, 8.1091e-02, -2.3501e-01, 2.2201e-01, -9.193e-02, 1.3886e-02, 0.0),
    8: (2.2757, -4.7545e-02, 5.3958e-02, -7.484e-02, 5.7828e-02, -2.4306e-02, 4.0471e-03, 0.0),
    9: (-99.0, -3.2477e-01, 1.8821e-01, -8.6589e-02, 3.1711e-02, -1.8108e-02, 4.2662e-03, 3.9648e-03),
    10: (-11.461, -1.4206e-01, 1.1695e-01, 1.5763e-01, -4.2753e-01, 5.1219e-01, -3.1283e-01, 8.0612e-02),
    12: (3.6193, -1.8668e-02, 2.9422e-03, -8.6356e-02, 1.4102e-01, -1.0344e-01, 3.512e-02, -4.384e-03),
    13: (-0.10585, -6.7722e-02, 2.9489e-02, 9.3888e-03, -1.5542e-02, 4.8536e-03, -7.4142e-04, 1.1393e-04),
    14: (-9.6001, -2.7691e-01, 3.9315e-01, -2.9595e-01, 1.2624e-01, -3.0431e-02, 3.9266e-03, -2.132e-04),
    15: (-5.4009, -9.588e-02, 2.0372e-01, -1.9761e-01, 1.0083e-01, -2.8986e-02, 4.441e-03, -2.8008e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466444B2/embodiment-5")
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
