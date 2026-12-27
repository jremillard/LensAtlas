"""US8964308B2/embodiment-5: miniature camera lens, 5 elements, 3.6 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.6 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.113, 0.724, (1.544, 55.9)),  # 1
    (-2.968, -0.152, None),
    (INF, 0.46, None),  # 3: stop
    (-100.0, 0.23, (1.64, 23.3)),
    (2.696, 0.188, None),  # 5
    (5.705, 0.469, (1.535, 56.3)),
    (-4.287, 0.387, None),
    (-0.728, 0.264, (1.64, 23.3)),
    (-0.967, 0.045, None),
    (1.414, 1.082, (1.535, 56.3)),  # 10
    (1.415, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.505, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.5332, -4.1405e-02, -1.8348e-02, -3.1663e-02, -6.2073e-02, 1.3623e-01, -8.6482e-02, 0.0),
    2: (-14.429, -1.4386e-01, 6.0108e-02, -4.9175e-02, 2.6449e-02, -9.8098e-02, 8.1892e-02, 0.0),
    4: (-1.0, -1.8972e-01, 2.1003e-01, -1.5384e-01, -2.3333e-02, 6.8831e-02, -3.4432e-02, 0.0),
    5: (-26.375, -7.5168e-02, -1.6993e-02, 1.5263e-01, -2.9115e-01, 1.8506e-01, -4.1275e-02, 0.0),
    6: (3.0, -1.2675e-01, -3.3771e-03, 4.3135e-02, 6.1845e-03, -3.9735e-02, 3.8259e-02, -1.0683e-02),
    7: (-2.2262, -6.7222e-02, -3.519e-02, 4.3643e-02, 3.3982e-02, -1.8315e-02, -1.5956e-02, 9.2137e-03),
    8: (-3.8211, -5.8751e-02, -1.6804e-02, 1.2045e-01, -4.8357e-02, -7.797e-03, 2.2879e-03, 2.0825e-04),
    9: (-0.73332, 1.6729e-01, -4.0552e-02, 2.125e-02, 1.1734e-02, -2.0035e-03, -2.1788e-03, 6.587e-04),
    10: (-12.866, -1.2031e-01, 4.934e-02, -4.2593e-02, 2.1526e-02, -5.6035e-03, 8.6236e-04, -6.209e-05),
    11: (-5.6116, -5.9863e-02, 2.1984e-02, -8.7317e-03, 2.3043e-03, -3.7444e-04, 3.3248e-05, -1.2553e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-5")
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
