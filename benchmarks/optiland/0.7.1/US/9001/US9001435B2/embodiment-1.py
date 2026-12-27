"""US9001435B2/embodiment-1: miniature camera lens, 5 elements, 3.81 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.81 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.362, None),  # 1: stop
    (1.362, 0.601, (1.544, 55.9)),
    (13.006, 0.04, None),
    (-73.637, 0.23, (1.64, 23.3)),
    (5.357, 0.47, None),  # 5
    (-6.035, 0.311, (1.64, 23.3)),
    (-8.304, 0.408, None),
    (-14.628, 0.367, (1.64, 23.3)),
    (100.0, 0.1, None),
    (1.763, 0.869, (1.544, 55.9)),  # 10
    (1.476, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.15498, -2.9943e-02, 1.3823e-01, -4.1295e-01, 5.6985e-01, -3.302e-01, 6.9456e-03, 0.0),
    3: (3.8414, -9.3516e-02, -1.7113e-01, 1.2046e+00, -2.3636e+00, 1.9706e+00, -6.1993e-01, 0.0),
    4: (5.0, -9.97e-02, 5.4017e-02, 7.865e-01, -1.9237e+00, 1.8275e+00, -5.7724e-01, 0.0),
    5: (-30.0, 2.3973e-02, 1.664e-01, -1.2886e-01, 7.1522e-02, -7.9945e-02, 2.7088e-01, 0.0),
    6: (4.5682, -1.5976e-01, -2.5885e-01, -1.1771e-01, 3.1218e+00, -8.7094e+00, 1.0096e+01, -4.1658e+00),
    7: (28.786, -1.0718e-01, -7.585e-02, -8.3358e-01, 3.0583e+00, -4.5438e+00, 3.2813e+00, -9.0061e-01),
    8: (5.0, 4.0916e-01, -8.3876e-01, 8.5933e-01, -6.3119e-01, 2.6737e-01, -5.4182e-02, 4.0493e-03),
    9: (-30.0, 1.6502e-01, -2.3039e-01, 1.3267e-01, -5.9643e-02, 2.0668e-02, -4.143e-03, 3.3279e-04),
    10: (-3.2529, -3.7273e-01, 2.541e-01, -1.0153e-01, 2.6075e-02, -4.1756e-03, 3.7732e-04, -1.4672e-05),
    11: (-4.0097, -1.8274e-01, 1.1131e-01, -5.4596e-02, 1.7569e-02, -3.3631e-03, 3.4213e-04, -1.4138e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9001435B2/embodiment-1")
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
