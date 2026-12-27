"""US10948690B2/embodiment-6: miniature camera lens, 5 elements, 7.24 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.24 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.847, 1.092, (1.534, 55.9)),  # 1
    (-2.227, -0.154, None),
    (INF, 0.231, None),  # 3: stop
    (-1.911, 0.736, (1.64, 22.6)),
    (-2.352, 0.03, None),  # 5
    (-3.417, 0.239, (1.551, 43.6)),
    (2.447, 0.1, None),
    (INF, 0.188, None),
    (2.993, 0.268, (1.544, 53)),
    (2.964, 1.555, None),  # 10
    (-2.85, 1.698, (1.539, 56)),
    (-5.736, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.231, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.24292, -8.0557e-04, 4.6094e-03, -1.4331e-02, 1.3885e-02, -7.3799e-03, 1.2243e-03, 8.4151e-05, 0.0, 0.0),
    2: (-8.9102, 1.6031e-01, -4.0384e-01, 6.5521e-01, -6.6603e-01, 4.1088e-01, -1.4063e-01, 2.0575e-02, 0.0, 0.0),
    4: (-1.8823, 2.9751e-01, -6.3532e-01, 1.0845e+00, -1.2009e+00, 8.1725e-01, -3.0938e-01, 4.9708e-02, 0.0, 0.0),
    5: (2.0547, 5.1366e-01, -1.767e+00, 5.1719e+00, -8.8939e+00, 8.9888e+00, -4.89e+00, 1.0931e+00, 0.0, 0.0),
    6: (4.6698, 2.7311e-01, -1.2253e+00, 4.6056e+00, -8.9145e+00, 9.6814e+00, -5.5076e+00, 1.281e+00, 0.0, 0.0),
    7: (-38.159, -1.2049e-01, 2.3923e-01, -1.2245e-01, -8.1054e-01, 1.7331e+00, -1.455e+00, 5.0951e-01, 0.0, 0.0),
    9: (-49.104, -2.3046e-01, -2.1819e-01, 2.0174e-01, 1.1131e-01, -1.1358e+00, 1.7162e+00, -7.6201e-01, 0.0, 0.0),
    10: (-37.363, -5.8677e-02, -2.2171e-01, 4.1687e-01, -4.5867e-01, 4.1403e-01, -1.8073e-01, 2.0554e-02, 0.0, 0.0),
    11: (-5.9949, -5.8643e-02, 4.9969e-02, -8.0554e-02, 8.9935e-02, -7.0215e-02, 3.8135e-02, -1.3818e-02, 3.0727e-03, -3.1703e-04),
    12: (-0.59619, -6.0658e-02, 5.0858e-02, -3.8289e-02, 1.7917e-02, -5.1153e-03, 8.2984e-04, -5.92e-05, -1.0129e-06, 2.8317e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10948690B2/embodiment-6")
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
