"""US11092785B2/embodiment-3: miniature camera lens, 4 elements, 3.65 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.65 / 2.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.313, None),  # 1: stop
    (1.307, 0.599, (1.545, 56.1)),
    (5.903, 0.119, None),
    (-66.205, 0.189, (1.686, 18.4)),
    (6.348, 0.145, None),  # 5
    (INF, 0.142, None),
    (INF, 0.336, (1.584, 28.2)),
    (INF, 0.407, None),
    (8.122, 0.38, (1.584, 28.2)),
    (-136.799, 0.329, None),  # 10
    (2.881, 0.659, (1.534, 55.9)),
    (1.375, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.11083, -3.2358e-02, 1.4153e-01, -6.2798e-01, 1.3488e+00, -1.7667e+00, 1.2144e+00, -3.905e-01, 0.0, 0.0),
    3: (8.6902, -1.0203e-01, -1.4048e-01, 9.9413e-01, -3.1368e+00, 5.2985e+00, -4.7561e+00, 1.7284e+00, 0.0, 0.0),
    4: (-99.0, -1.158e-01, 1.9775e-01, 1.236e+00, -5.0795e+00, 9.5976e+00, -9.1758e+00, 3.5453e+00, 0.0, 0.0),
    5: (-30.83, -4.5097e-02, 4.0953e-01, -2.7712e-02, 5.6301e-02, -1.3529e+00, 3.0989e+00, -1.8498e+00, 0.0, 0.0),
    7: (0.0, -2.9675e-01, 1.9362e-01, -1.1338e+00, 5.0058e+00, -1.2171e+01, 1.4871e+01, -6.9481e+00, 0.0, 0.0),
    8: (0.0, -1.9953e-01, -4.3834e-01, 2.3963e+00, -7.8381e+00, 1.6256e+01, -2.0982e+01, 1.6159e+01, -6.5579e+00, 1.0278e+00),
    9: (-12.33, 4.6278e-02, -3.8049e-01, 7.6774e-01, -1.6252e+00, 2.3222e+00, -2.1876e+00, 1.268e+00, -3.9557e-01, 5.0132e-02),
    10: (99.0, -2.5082e-02, 3.5453e-02, -1.4353e-01, 1.5042e-01, -1.172e-01, 7.1978e-02, -2.7405e-02, 5.459e-03, -4.3585e-04),
    11: (-4.3392, -3.7432e-01, 2.2809e-01, -9.1928e-02, 3.2008e-02, -8.9586e-03, 1.7432e-03, -2.1298e-04, 1.4586e-05, -4.2711e-07),
    12: (-0.9767, -3.5377e-01, 2.3906e-01, -1.3348e-01, 5.2189e-02, -1.348e-02, 2.2114e-03, -2.1904e-04, 1.1877e-05, -2.6998e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 9, 4: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11092785B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
