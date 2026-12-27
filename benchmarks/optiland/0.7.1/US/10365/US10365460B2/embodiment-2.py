"""US10365460B2/embodiment-2: miniature camera lens, 7 elements, 5.06 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.06 / 1.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.608, None),  # 1: stop
    (2.571, 0.736, (1.544, 56)),
    (12.642, 0.057, None),
    (-74.009, 0.567, (1.544, 56)),
    (-20.884, 0.08, None),  # 5
    (2.385, 0.26, (1.639, 23.5)),
    (1.634, 0.49, None),
    (11.626, 1.228, (1.544, 56)),
    (-2.073, 0.09, None),
    (-1.424, 0.589, (1.634, 23.8)),  # 10
    (-1.688, 0.05, None),
    (-17.881, 0.429, (1.614, 26)),
    (-27.778, 0.86, None),
    (-7.966, 0.5, (1.534, 55.9)),
    (3.099, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5523, 1.0599e-02, 1.7788e-03, -1.2771e-03, 9.6918e-04, -4.3131e-04, 1.8078e-04, -2.9294e-05),
    3: (-20.954, -2.5037e-02, 2.0292e-02, -8.721e-03, 4.5243e-03, 1.9186e-03, -1.4042e-03, 1.89e-04),
    4: (-3.3619, -3.1524e-03, 2.1643e-02, -1.6771e-02, 1.1051e-02, -5.299e-04, -1.1647e-03, 2.2408e-04),
    5: (-1.0, 4.6926e-02, -1.5196e-02, 5.0327e-03, -6.6234e-03, 5.4235e-03, -2.1161e-03, 3.2064e-04),
    6: (-1.5093, -9.4761e-02, 4.5017e-02, -4.0374e-02, 2.202e-02, -7.6499e-03, 1.5482e-03, -1.4159e-04),
    7: (-3.248, -5.634e-02, 3.987e-02, -2.7116e-02, 1.1332e-02, -2.8391e-03, 5.055e-04, -5.4542e-05),
    8: (-1.0, -7.4477e-03, 7.0249e-03, -1.2646e-02, 1.3779e-02, -8.5453e-03, 2.5686e-03, -2.8558e-04),
    9: (-3.118, 6.7859e-03, -3.1564e-02, 1.8215e-02, -2.233e-03, -1.5897e-03, 6.2095e-04, -6.0668e-05),
    10: (-1.1951, 1.3165e-01, -9.2973e-02, 5.502e-02, -2.2317e-02, 5.9484e-03, -8.8843e-04, 5.4402e-05),
    11: (-5.1499, 2.523e-02, -2.1217e-03, -8.504e-03, 4.1235e-03, -9.1531e-04, 1.1323e-04, -6.3605e-06),
    12: (4.5626, -4.5464e-02, 4.711e-02, -3.7405e-02, 1.484e-02, -3.4001e-03, 4.3644e-04, -2.3716e-05),
    13: (6.4513, -1.0274e-01, 7.2963e-02, -3.6222e-02, 1.0607e-02, -1.6772e-03, 1.3437e-04, -4.3091e-06),
    14: (-6.693, -8.0545e-02, 1.9314e-02, -2.6261e-03, 3.9119e-04, -4.8759e-05, 3.2908e-06, -8.6817e-08),
    15: (-14.876, -2.1049e-02, 2.1789e-03, 1.4977e-04, -9.3967e-05, 1.3266e-05, -8.5447e-07, 2.1338e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10365460B2/embodiment-2")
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
