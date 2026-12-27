"""US9857563B2/embodiment-7: miniature camera lens, 6 elements, 6.59 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.59 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.705, None),  # 1
    (1.64, 1.254, (1.544, 55.9)),
    (-10.021, 0.042, None),
    (-118.838, 0.22, (1.66, 20.4)),
    (5.751, 0.252, None),  # 5: stop
    (-44.268, 0.232, (1.66, 20.4)),
    (3.414, 0.379, None),
    (-101.065, 0.35, (1.66, 20.4)),
    (-5.41, 0.04, None),
    (-4.994, 0.24, (1.544, 55.9)),  # 10
    (24.026, 1.316, None),
    (-4.833, 0.786, (1.535, 55.8)),
    (-16.876, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.325, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.093055, 9.1682e-07, -9.1998e-04, 2.5092e-03, -1.9273e-03, 3.96e-04, 0.0, 0.0),
    3: (47.712, 9.5933e-02, -2.5379e-01, 3.3532e-01, -1.9939e-01, 4.5634e-02, 0.0, 0.0),
    4: (-90.0, 1.3432e-01, -3.8822e-01, 4.3243e-01, -8.1553e-02, -1.353e-01, 6.2224e-02, 0.0),
    5: (13.366, 1.3019e-01, -2.9426e-01, 3.3373e-01, 4.574e-02, -1.1224e-01, -1.744e-02, 0.0),
    6: (48.848, 6.046e-02, -1.0782e-01, 6.8236e-02, 8.4542e-01, -1.8546e+00, 1.7123e+00, -6.3315e-01),
    7: (-6.3883, 2.1642e-03, -1.7372e-01, 5.5781e-01, -6.5588e-01, 3.3399e-01, 0.0, 0.0),
    8: (90.0, -1.0075e-01, -3.4301e-01, 6.4452e-01, -1.2472e+00, 8.7703e-01, 0.0, 0.0),
    9: (-89.284, -5.6789e-01, 1.5955e+00, -3.4079e+00, 3.5509e+00, -1.1759e+00, -6.7293e-01, 4.6973e-01),
    10: (21.379, -7.1617e-01, 2.626e+00, -5.0644e+00, 5.0178e+00, -1.518e+00, -1.0454e+00, 6.336e-01),
    11: (-17.874, -1.695e-01, 6.4236e-01, -1.1184e+00, 1.1935e+00, -7.7433e-01, 2.7273e-01, -3.98e-02),
    12: (-52.001, -1.2888e-01, 1.1479e-01, -6.936e-02, 2.8484e-02, -6.9449e-03, 9.0742e-04, -4.9413e-05),
    13: (-35.331, -1.1683e-01, 7.328e-02, -3.792e-02, 1.3507e-02, -3.1744e-03, 4.4109e-04, -2.6422e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857563B2/embodiment-7")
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
