"""US9706093B2/embodiment-2: miniature camera lens, 7 elements, 5.06 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.06 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.357, None),  # 1: stop
    (2.33, 0.614, (1.53, 55.8)),
    (-99.868, 0.035, None),
    (3.455, 0.28, (1.645, 22.5)),
    (1.991, 0.494, None),  # 5
    (8.603, 0.3, (1.645, 22.5)),
    (6.109, 0.1, None),
    (8.095, 0.876, (1.544, 55.9)),
    (-9.349, 0.311, None),
    (-3.155, 0.28, (1.645, 22.5)),  # 10
    (-3.169, 0.043, None),
    (4.675, 0.626, (1.544, 55.9)),
    (10.771, 0.75, None),
    (-98.801, 0.698, (1.544, 55.9)),
    (2.515, 0.45, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.23037, 5.6921e-05, 4.8418e-04, 6.6822e-04, -3.4212e-03, 3.7758e-03, -1.2641e-03, 0.0),
    3: (40.0, -1.0429e-02, 4.9295e-02, -5.4086e-02, 2.9751e-02, -7.2292e-03, 4.8057e-06, 0.0),
    4: (-1.8898, -6.9298e-02, 9.2487e-02, -8.6006e-02, 4.9885e-02, -1.683e-02, 2.1011e-03, 0.0),
    5: (-6.3424, 2.9701e-02, -3.1419e-03, 1.3646e-02, -1.4922e-02, 7.2981e-03, -1.4579e-03, 0.0),
    6: (-90.0, -1.1492e-02, -1.2996e-02, 2.7319e-03, -6.5651e-04, -1.2768e-03, 2.8886e-04, 0.0),
    7: (-43.634, -2.9931e-02, -6.1899e-03, -1.6139e-03, 1.0947e-03, -2.582e-04, 0.0, 0.0),
    8: (-90.0, -2.505e-02, 1.0299e-03, -3.6814e-04, 2.3267e-03, -3.8122e-04, 0.0, 0.0),
    9: (14.539, -6.7774e-02, 3.4035e-02, -1.2092e-02, -9.0795e-03, 1.0919e-02, -4.051e-03, 5.4744e-04),
    10: (0.5318, -4.5438e-02, 1.6434e-01, -1.543e-01, 6.9007e-02, -1.5404e-02, 1.3508e-03, 0.0),
    11: (-15.614, -3.7227e-02, 8.6236e-02, -6.855e-02, 2.5335e-02, -4.4538e-03, 3.0174e-04, 0.0),
    12: (0.68937, 3.7883e-02, -8.9295e-02, 5.1711e-02, -1.851e-02, 3.4161e-03, -2.4545e-04, 0.0),
    13: (17.11, 3.0918e-02, -5.0912e-02, 2.1952e-02, -5.9551e-03, 8.7926e-04, -5.0842e-05, 0.0),
    14: (-90.0, -7.6728e-02, 1.7296e-03, 5.5386e-03, -2.5601e-03, 6.1264e-04, -6.9372e-05, 2.9195e-06),
    15: (-2.9948, -6.9917e-02, 1.918e-02, -4.101e-03, 5.8622e-04, -5.1745e-05, 2.5142e-06, -5.1815e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-2")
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
