"""US9001435B2/embodiment-9: miniature camera lens, 5 elements, 3.79 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.79 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.361, 0.592, (1.544, 55.9)),  # 1
    (14.289, 0.018, None),
    (INF, 0.024, None),  # 3: stop
    (273.101, 0.232, (1.639, 23.5)),
    (4.635, 0.461, None),  # 5
    (-6.052, 0.324, (1.614, 25.6)),
    (-8.653, 0.405, None),
    (-17.458, 0.37, (1.64, 23.3)),
    (70.901, 0.1, None),
    (1.815, 0.924, (1.544, 55.9)),  # 10
    (1.5, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.15841, -3.2509e-02, 1.4266e-01, -4.1548e-01, 5.6813e-01, -3.2689e-01, 6.5859e-03, 0.0),
    2: (5.0, -8.4641e-02, -1.7047e-01, 1.2053e+00, -2.3645e+00, 1.9735e+00, -6.2978e-01, 0.0),
    4: (5.0, -9.8975e-02, 6.019e-02, 7.8695e-01, -1.9279e+00, 1.8263e+00, -5.859e-01, 0.0),
    5: (-22.806, 2.238e-02, 1.7348e-01, -1.2676e-01, 5.9856e-02, -6.9743e-02, 2.7089e-01, 0.0),
    6: (4.9999, -1.7019e-01, -2.5252e-01, -1.2182e-01, 3.1315e+00, -8.7135e+00, 1.0096e+01, -4.1657e+00),
    7: (38.218, -1.1086e-01, -8.1046e-02, -8.2827e-01, 3.0599e+00, -4.5466e+00, 3.2785e+00, -8.9853e-01),
    8: (4.3738, 4.089e-01, -8.3908e-01, 8.6004e-01, -6.3077e-01, 2.6739e-01, -5.4179e-02, 3.9467e-03),
    9: (-30.0, 1.6378e-01, -2.3056e-01, 1.3261e-01, -5.9556e-02, 2.068e-02, -4.1446e-03, 3.3115e-04),
    10: (-3.2135, -3.7203e-01, 2.5417e-01, -1.0153e-01, 2.6075e-02, -4.1755e-03, 3.7732e-04, -1.4701e-05),
    11: (-3.8245, -1.8318e-01, 1.1141e-01, -5.4563e-02, 1.7571e-02, -3.3634e-03, 3.421e-04, -1.4143e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-9")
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
