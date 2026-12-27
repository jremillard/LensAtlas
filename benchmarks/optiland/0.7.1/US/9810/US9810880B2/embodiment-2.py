"""US9810880B2/embodiment-2: miniature camera lens, 6 elements, 4.06 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.06 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.339, None),  # 1: stop
    (1.568, 0.577, (1.544, 55.9)),
    (7.583, 0.12, None),
    (-86.231, 0.25, (1.661, 20.4)),
    (4.733, 0.284, None),  # 5
    (3.985, 0.359, (1.544, 55.9)),
    (4.91, 0.15, None),
    (3.134, 0.24, (1.584, 28.2)),
    (3.162, 0.403, None),
    (19.192, 0.588, (1.544, 55.9)),  # 10
    (-2.004, 0.476, None),
    (-4.506, 0.4, (1.544, 55.9)),
    (1.882, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.313, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.64312, -2.85e-02, 2.8033e-02, -8.2725e-02, 4.833e-02, 1.2865e-02, -3.3418e-02, 0.0),
    3: (-11.897, -5.2257e-02, 2.0897e-02, 5.809e-02, -1.6367e-01, 1.2721e-01, -3.8886e-02, 0.0),
    4: (90.0, -1.0242e-01, 1.9801e-01, -1.357e-01, 6.7405e-03, 5.1443e-02, -1.2e-02, 0.0),
    5: (-36.166, -2.7257e-02, 1.3997e-01, -2.3695e-02, -1.2324e-01, 1.5274e-01, -2.1958e-02, 0.0),
    6: (-50.0, -1.6246e-02, -6.7856e-02, -9.8264e-02, 1.9542e-01, -2.6435e-01, 1.3853e-01, 0.0),
    7: (-62.206, -1.4485e-01, 2.0552e-01, -3.2463e-01, 1.3119e-01, 1.8951e-02, -1.863e-02, 0.0),
    8: (-44.557, -2.7522e-01, 1.9553e-01, 5.8298e-02, -2.093e-01, 1.3873e-01, -1.6209e-02, -1.1271e-02),
    9: (-6.5964, -3.321e-01, 2.3408e-01, -5.6442e-02, -5.7302e-02, 1.1315e-01, -7.1898e-02, 1.5056e-02),
    10: (-1.0602, -2.4597e-02, -7.7724e-02, 3.5887e-02, -2.757e-02, 2.9317e-02, -1.5471e-02, 2.8451e-03),
    11: (-13.879, -1.2564e-01, 1.5038e-01, -1.7464e-01, 1.0839e-01, -3.4301e-02, 5.4967e-03, -3.6967e-04),
    12: (-37.898, -3.3129e-01, 2.4915e-01, -1.4999e-01, 6.5012e-02, -1.6383e-02, 2.1317e-03, -1.1142e-04),
    13: (-15.419, -1.2373e-01, 6.5362e-02, -2.4828e-02, 6.0096e-03, -8.8882e-04, 7.1246e-05, -2.315e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9810880B2/embodiment-2")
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
