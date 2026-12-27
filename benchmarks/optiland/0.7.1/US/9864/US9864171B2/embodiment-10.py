"""US9864171B2/embodiment-10: miniature camera lens, 5 elements, 6.86 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.86 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.608, None),  # 1: stop
    (1.55, 0.903, (1.544, 55.9)),
    (14.929, 0.183, None),
    (82.522, 0.23, (1.639, 23.5)),
    (2.945, 0.6, None),  # 5
    (8.038, 0.27, (1.639, 23.5)),
    (9.492, 1.533, None),
    (-7.93, 0.33, (1.544, 55.9)),
    (2.987, 0.081, None),
    (8.899, 0.94, (1.639, 23.5)),  # 10
    (-82.648, -0.15, None),
    (INF, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10244, 6.5087e-03, -4.2026e-03, 1.4346e-02, -1.0901e-02, 5.3153e-03, 0.0, 0.0),
    3: (-20.146, -2.824e-02, -9.7357e-03, 2.0707e-01, -3.3161e-01, 2.3561e-01, -6.7356e-02, 0.0),
    4: (-90.0, -1.0656e-01, 1.9393e-01, 1.2249e-01, -5.4978e-01, 4.9937e-01, -1.6503e-01, 0.0),
    5: (-0.68961, -4.2064e-02, 2.7004e-01, -7.5688e-02, -1.2818e-01, 9.2276e-02, 0.0, 0.0),
    6: (31.659, -8.4454e-04, 6.0102e-02, 1.2901e-01, -2.3167e-01, 1.5188e-01, -4.1137e-02, 0.0),
    7: (61.82, 1.2491e-02, 6.6204e-02, 6.8213e-02, -1.2032e-01, 8.5367e-02, -3.0779e-02, 0.0),
    8: (-3.6426, -1.5183e-01, -2.6433e-02, 8.1244e-02, -3.5861e-02, 3.0168e-03, 1.6298e-03, -3.1082e-04),
    9: (-0.50041, -1.8485e-01, 4.257e-02, 3.1215e-02, -2.7505e-02, 8.8682e-03, -1.3744e-03, 8.4948e-05),
    10: (0.058973, -9.4065e-02, 9.4456e-02, -4.8005e-02, 1.3889e-02, -2.3808e-03, 2.2194e-04, -8.6768e-06),
    11: (-89.999, -9.884e-02, 7.8507e-02, -3.2882e-02, 8.0008e-03, -1.1654e-03, 9.3439e-05, -3.1703e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-10")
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
