"""US9784945B1/embodiment-2: wide-angle lens, 4 elements, 1.38 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.38 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.15, 0.55, (1.544, 55.9)),  # 1
    (1.499, 0.948, None),
    (INF, 0.055, None),  # 3: stop
    (2.055, 1.024, (1.544, 55.9)),
    (-0.835, 0.044, None),  # 5
    (-5.672, 0.651, (1.535, 55.7)),
    (-2.11, 0.123, None),
    (8.095, 0.296, (1.64, 23.3)),
    (1.204, 0.25, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.237, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 3.7413e-01, -3.8745e-01, 3.4422e-01, -2.0624e-01, 6.1224e-02, -6.8685e-03),
    2: (0.81237, 6.6908e-01, 8.1893e-01, -6.6003e+00, 2.028e+01, -3.0243e+01, 1.6752e+01),
    4: (-57.134, 5.3375e-01, -3.2356e+00, 1.0026e+01, -2e+01, 1.6183e+01, 3.234e+00),
    5: (-0.22646, 4.3573e-01, -8.3562e-01, 7.4905e-01, -1.8309e-01, 1.7362e-02, 7.4138e-02),
    6: (28.255, 5.0337e-01, -1.4952e+00, 2.6564e+00, -4.7845e+00, 5.3801e+00, -2.2292e+00),
    7: (1.7871, 3.4609e-01, -5.9431e-01, 1.214e+00, -2.7372e+00, 2.9997e+00, -1.1349e+00),
    8: (-100.0, -2.9813e-01, -1.6253e-01, -8.9866e-02, 3.0785e-01, 2.0619e-01, -2.9431e-01),
    9: (-0.28089, -3.366e-01, -1.5686e-01, 3.7843e-01, -2.9888e-01, 1.0991e-01, -1.8209e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-2")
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
