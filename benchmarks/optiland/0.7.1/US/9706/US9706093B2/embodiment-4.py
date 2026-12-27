"""US9706093B2/embodiment-4: miniature camera lens, 7 elements, 5.01 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.01 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.902, 0.72, (1.544, 55.9)),  # 1
    (-494.868, -0.021, None),
    (INF, 0.075, None),  # 3: stop
    (14.834, 0.28, (1.639, 23.5)),
    (2.907, 0.243, None),  # 5
    (4.761, 0.31, (1.544, 55.9)),
    (5.009, 0.275, None),
    (3.535, 0.261, (1.639, 23.5)),
    (3.757, 0.527, None),
    (-5.784, 0.35, (1.544, 55.9)),  # 10
    (-2.155, 0.1, None),
    (10.815, 0.252, (1.544, 55.9)),
    (7.682, 0.828, None),
    (-123.133, 0.35, (1.535, 55.7)),
    (2.208, 0.5, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.028365, -1.9682e-03, -1.2153e-02, 6.2481e-03, -6.2637e-03, -1.1261e-03, 3.5097e-04, 0.0),
    2: (40.0, -4.9986e-02, 5.6258e-02, -5.1966e-02, 2.6345e-02, -7.7454e-03, 6.1149e-04, 0.0),
    4: (74.888, -5.3683e-02, 6.9567e-02, -1.644e-02, -1.4315e-02, 2.1868e-02, -7.4544e-03, 0.0),
    5: (-5.4258, 1.3309e-02, 2.1902e-02, 2.8009e-03, -1.7157e-03, 1.2151e-02, -5.0219e-03, 0.0),
    6: (-9.0008, -1.3494e-02, -2.6631e-02, -4.8479e-03, 1.8765e-03, 1.3261e-03, 2.8638e-03, 0.0),
    7: (-58.696, -7.2549e-04, -1.6367e-02, -1.6498e-02, 1.5069e-03, 2.371e-03, 0.0, 0.0),
    8: (-21.72, -8.0618e-02, 8.2741e-03, -2.0263e-03, -7.2685e-04, -4.6111e-04, 0.0, 0.0),
    9: (-14.572, -9.239e-02, 2.2205e-02, -7.796e-03, -8.4503e-03, 1.1072e-02, -4.0035e-03, 5.7635e-04),
    10: (9.437, -3.8094e-02, 7.6432e-02, -6.1773e-02, 1.8679e-02, -4.1448e-03, 6.5218e-04, 0.0),
    11: (-2.6024, 1.9803e-02, -2.7741e-02, 4.1832e-02, -2.9417e-02, 8.792e-03, -9.56e-04, 0.0),
    12: (6.545, 1.5459e-01, -2.7727e-01, 1.6853e-01, -5.9824e-02, 1.1264e-02, -8.4119e-04, 0.0),
    13: (12.271, 1.367e-01, -2.439e-01, 1.4238e-01, -4.7479e-02, 8.3325e-03, -5.8689e-04, 0.0),
    14: (-1.0, -1.1234e-01, 3.0671e-02, -3.3143e-03, 4.5884e-06, 3.7912e-05, -3.7642e-06, 1.2206e-07),
    15: (-9.3112, -8.2655e-02, 2.1042e-02, -2.732e-03, 1.6236e-04, -6.6474e-06, 6.2516e-07, -2.9975e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-4")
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
