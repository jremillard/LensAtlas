"""US10156704B1/embodiment-1: miniature camera lens, 7 elements, 4.007 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.007 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (4.264, 0.18, (1.7225, 29.23)),
    (2.77, 0.102, None),
    (2.975, 0.602, (1.5445, 55.99)),
    (-12.164, 0.03, None),  # 5
    (3.952, 0.232, (1.6713, 19.24)),
    (3.661, 0.44, None),
    (11.439, 0.49, (1.6713, 19.24)),
    (4.652, 0.35, None),
    (-10.36, 1.049, (1.5352, 56.12)),  # 10
    (-1.065, 0.02, None),
    (7.433, 0.561, (1.5352, 56.12)),
    (4.79, 0.1, None),
    (6.26, 0.432, (1.713, 53.87)),
    (1.455, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.2822, -2.2949e-02, -2.9184e-03, 6.9646e-03, 4.4571e-03, -3.859e-03, 9.379e-04, 0.0),
    3: (-1.8745, -1.4787e-02, -3.5317e-03, 1.2611e-02, 7.7266e-03, -6.5653e-03, 4.4393e-03, 0.0),
    4: (-5.665, -1.5993e-02, -2.2354e-02, -2.1897e-02, 2.1442e-03, 1.3327e-02, -1.5728e-02, 0.0),
    5: (116.74, -6.8674e-02, -1.411e-02, -9.7053e-03, 1.0611e-03, 2.0557e-03, -3.4e-03, 4.9837e-04),
    6: (0.0, -6.1207e-03, 4.722e-03, 4.0872e-03, -5.1647e-03, -5.0103e-04, 9.4943e-05, -4.2082e-05),
    7: (0.0, -5.6908e-04, 9.9202e-03, 2.7303e-03, -1.6427e-03, -3.5353e-03, 4.7818e-04, -4.2074e-04),
    8: (0.44244, -1.0953e-01, -1.0082e-02, -8.4418e-03, 9.2449e-03, 6.6641e-03, 4.5607e-04, -2.249e-03),
    9: (8.0471, -7.2977e-02, -6.0201e-03, -3.1679e-04, -7.7879e-04, 2.6877e-04, 0.0, 0.0),
    10: (5.5738, -1.6305e-03, 1.5274e-02, -8.7971e-03, -1.0797e-04, 4.9164e-04, 0.0, 0.0),
    11: (-2.8017, -6.5882e-02, 1.8926e-02, -2.1192e-03, 5.9144e-04, 0.0, 0.0, 0.0),
    12: (7.9512, -2.2253e-02, 1.8758e-03, 8.2933e-05, -3.1977e-05, 0.0, 0.0, 0.0),
    13: (-0.91695, -1.6895e-03, -9.5843e-05, -5.789e-06, 2.221e-06, 0.0, 0.0, 0.0),
    14: (-0.60625, 8.5432e-05, -1.8866e-04, -9.5916e-06, -6.0597e-08, 0.0, 0.0, 0.0),
    15: (-6.6396, -1.0127e-02, 1.9224e-03, -2.1415e-04, 8.3855e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10156704B1/embodiment-1")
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
