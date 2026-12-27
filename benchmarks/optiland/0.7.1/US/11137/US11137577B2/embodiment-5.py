"""US11137577B2/embodiment-5: miniature camera lens, 6 elements, 5.52 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.52 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.53, None),  # 1: stop
    (1.531, 0.809, (1.545, 56.1)),
    (-29.768, 0.199, None),
    (-12.456, 0.15, (1.639, 23.5)),
    (3.106, 0.352, None),  # 5
    (INF, 0.239, None),
    (-200.0, 0.21, (1.68, 18.4)),
    (-17.222, 1.08, None),
    (2.97, 0.484, (1.544, 56)),
    (1.599, 0.25, None),  # 10
    (10.601, 0.6, (1.614, 26)),
    (-200.0, 0.19, None),
    (-3.029, 0.3, (1.642, 22.5)),
    (-5.195, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.146, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.2995, 1.2753e-02, -4.4705e-03, 1.8988e-02, -1.4503e-02, 6.3436e-03, 0.0, 0.0, 0.0),
    3: (39.824, 1.3774e-02, 3.5003e-02, -4.5971e-02, 3.5448e-02, -1.1857e-02, 0.0, 0.0, 0.0),
    4: (-60.193, 1.5872e-02, 1.5011e-01, -2.1889e-01, 1.5261e-01, -5.3257e-02, 0.0, 0.0, 0.0),
    5: (-28.538, 1.3064e-01, 8.1066e-02, -1.4776e-01, 2.4142e-01, -1.8664e-01, 6.2724e-02, 0.0, 0.0),
    7: (-99.0, -1.6825e-01, 1.899e-01, -1.4602e-01, 3.1054e-01, -2.5167e-01, 6.3201e-02, 0.0, 0.0),
    8: (-99.0, -1.5614e-01, 1.8109e-01, -1.0968e-01, 1.6128e-01, -7.1181e-02, 0.0, 0.0, 0.0),
    9: (-2.0925, -2.3395e-01, 1.4141e-01, -1.9625e-01, 1.7373e-01, -8.0554e-02, 1.8842e-02, -1.7453e-03, 0.0),
    10: (-8.9661, -7.2431e-02, 2.4968e-04, 6.663e-04, 8.3436e-03, -7.1291e-03, 2.5411e-03, -4.3139e-04, 2.849e-05),
    11: (-98.362, -1.0247e-01, 7.3516e-02, -1.0326e-02, -1.0689e-02, 5.7661e-03, -1.2253e-03, 1.2294e-04, -4.8082e-06),
    12: (-99.0, 3.1757e-02, -4.3046e-02, 2.9727e-02, -1.299e-02, 3.0553e-03, -3.5427e-04, 1.6008e-05, 0.0),
    13: (-20.06, 5.1602e-02, -8.355e-03, -1.8489e-03, 8.9884e-04, -1.2705e-04, 6.1767e-06, 0.0, 0.0),
    14: (-55.96, -9.6956e-02, 7.4041e-02, -2.1285e-02, 3.1607e-03, -2.4564e-04, 7.9157e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-5")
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
