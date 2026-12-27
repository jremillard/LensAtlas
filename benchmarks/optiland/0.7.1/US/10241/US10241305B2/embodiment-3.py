"""US10241305B2/embodiment-3: miniature camera lens, 6 elements, 3.77 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.77 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.446, 0.625, (1.545, 56)),  # 1
    (3.79, 0.07, None),
    (INF, 0.098, None),  # 3: stop
    (2.879, 0.22, (1.66, 20.4)),
    (1.974, 0.268, None),  # 5
    (15.092, 0.501, (1.545, 56)),
    (-2.034, 0.059, None),
    (-1.809, 0.32, (1.66, 20.4)),
    (-5.539, 0.291, None),
    (6.764, 0.485, (1.639, 23.5)),  # 10
    (-2.554, 0.23, None),
    (95.626, 0.32, (1.566, 37.4)),
    (1.202, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.346, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.48952, -1.4836e-02, -4.0979e-03, 9.169e-03, -2.1859e-02, 2.105e-02, -6.8207e-03, 0.0),
    2: (-4.8411, -7.5114e-02, 8.1397e-02, -1.9825e-02, 5.3689e-03, -2.8356e-02, 1.4325e-02, 0.0),
    4: (-52.538, -2.8102e-02, -4.2481e-01, 1.2271e+00, -1.6118e+00, 9.8794e-01, -2.5707e-01, 0.0),
    5: (-15.108, 4.5751e-02, -3.0403e-01, 1.0745e+00, -1.5116e+00, 1.0787e+00, -3.0285e-01, 0.0),
    6: (48.644, -3.5746e-02, -7.1675e-02, -5.7011e-02, 2.4414e-01, -2.2649e-01, 9.4615e-02, 0.0),
    7: (-1.8102, 2.1881e-01, -8.326e-01, 1.2748e+00, -9.4349e-01, 3.143e-01, -2.7514e-02, 0.0),
    8: (-1.3367, 2.1099e-01, -7.8154e-01, 1.4454e+00, -1.064e+00, 2.0572e-01, 1.2284e-01, -5.1565e-02),
    9: (2.1588, -6.4915e-02, -2.4568e-01, 6.8112e-01, -7.6323e-01, 4.9388e-01, -1.7162e-01, 2.4045e-02),
    10: (-1.6811, 3.3292e-02, -2.8297e-01, 1.8017e-01, 9.2005e-03, -8.4066e-02, 4.5267e-02, -7.4986e-03),
    11: (-19.323, 1.9122e-01, -4.7136e-01, 3.9297e-01, -1.9447e-01, 6.441e-02, -1.2947e-02, 1.1459e-03),
    12: (-1.0, -2.7409e-01, -7.5266e-02, 1.9959e-01, -1.0147e-01, 2.463e-02, -3.0197e-03, 1.515e-04),
    13: (-7.1479, -2.2351e-01, 1.3714e-01, -5.3463e-02, 1.3317e-02, -2.1593e-03, 2.0527e-04, -8.2941e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-3")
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
