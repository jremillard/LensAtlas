"""US11940597B2/embodiment-2: telephoto lens, 4 elements, 12.56 mm, f/3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 12.56 / 3.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.575, None),  # 1
    (2.832, 2.483, (1.543, 62.9)),
    (-25.655, 0.053, None),
    (14.023, 0.887, (1.839, 23.9)),
    (2.295, 0.289, None),  # 5
    (INF, 0.23, None),  # 6: stop
    (5.314, 1.067, (1.704, 14)),
    (10.822, 0.239, None),
    (-17.195, 1.1, (1.634, 23.8)),
    (-18.835, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.459, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.019735, 4.824e-05, 8.7141e-05, -6.5387e-05, 2.4119e-05, -2.9079e-06, 1.389e-08, 0.0),
    3: (0.0, 2.2265e-02, -3.082e-02, 3.1698e-02, -1.501e-02, 3.6399e-03, -1.0996e-03, 2.6999e-04),
    4: (0.0, -6.2159e-03, -1.8168e-02, 1.9755e-02, -2.8225e-03, -4.8065e-03, 1.9661e-03, -1.6419e-04),
    5: (-2.6153, -1.6485e-03, 4.5682e-03, -6.7564e-03, 4.135e-02, -4.7894e-02, 2.0056e-02, -2.6443e-03),
    7: (0.0, 1.3535e-02, 3.8687e-03, -4.6318e-03, 1.9445e-02, -1.1619e-02, -5.2645e-03, 4.1752e-03),
    8: (0.0, 1.9683e-02, 5.6418e-03, 1.3306e-02, -5.4764e-03, 2.5689e-02, -3.1855e-02, 1.0095e-02),
    9: (0.0, -2.2471e-02, 6.4581e-03, -7.0628e-03, 3.04e-02, -2.3075e-02, 5.5594e-03, -6.1269e-04),
    10: (0.0, -1.9684e-02, 5.0626e-04, -1.4144e-03, 2.3628e-03, -1.9859e-03, 6.9409e-04, -9.3026e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11940597B2/embodiment-2")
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
