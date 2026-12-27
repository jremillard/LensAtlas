"""US9989734B2/embodiment-2: miniature camera lens, 4 elements, 2.726 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.726 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.865870486, 0.543, (1.544, 56.09)),
    (71.71310883, 0.253, None),
    (16.63354937, 0.434, (1.642, 22.46)),
    (4.161274933, 0.244, None),  # 5
    (-1.653130086, 0.623, (1.544, 56.09)),
    (-0.696831801, 0.025, None),
    (1.39812464, 0.418, (1.544, 56.09)),
    (0.607743242, 0.363, None),
    (INF, 0.2, (1.517, 64.13)),  # 10
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.5458268, -4.868153e-02, 3.068901e-03, -1.213027e-01, -3.630126e-01, 9.81863e-01, -9.821233e-01, 0.0, 0.0, 0.0),
    3: (11.05355, -1.979421e-01, -1.0388e-01, -1.321495e-01, 4.101796e-01, -4.136062e-01, 7.958107e-02, 0.0, 0.0, 0.0),
    4: (0.4886188, -2.768294e-01, -8.357252e-02, -8.522807e-01, 2.676335e+00, -2.376063e+00, 7.367818e-01, 0.0, 0.0, 0.0),
    5: (11.3095, -2.649241e-02, -1.160021e-01, -2.063213e-01, 7.060168e-01, -7.186293e-01, 2.639884e-01, 0.0, 0.0, 0.0),
    6: (-6.860229, 2.958671e-01, -1.06229e+00, 4.197203e+00, -1.068009e+01, 1.568705e+01, -1.250197e+01, 4.198524e+00, 3.704785e-01, -4.192175e-01),
    7: (-1.638368, 2.659633e-01, -1.738986e-01, -2.048833e+00, 8.354253e+00, -1.60506e+01, 1.793108e+01, -1.174961e+01, 4.180885e+00, -6.21795e-01),
    8: (-25.76237, 2.563009e-01, -1.145274e+00, 2.300333e+00, -3.044869e+00, 2.686434e+00, -1.558627e+00, 5.715765e-01, -1.204374e-01, 1.113151e-02),
    9: (-4.842296, -1.116697e-01, 1.563365e-02, 6.216256e-02, -1.038014e-01, 8.169181e-02, -3.738868e-02, 1.008997e-02, -1.49022e-03, 9.257515e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9989734B2/embodiment-2")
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
