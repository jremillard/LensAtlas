"""US11493737B2/embodiment-3: miniature camera lens, 7 elements, 6.355 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.355 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.311305804, 0.508, (2.001, 29.13)),  # 1
    (23.41806008, 0.126, None),
    (INF, -0.043, None),  # 3: stop
    (11.94686699, 0.312, (1.661, 20.4)),
    (6.022274725, 0.676, None),  # 5
    (270.2166058, 0.755, (1.565, 58)),
    (-26.68005308, 0.288, None),
    (20.95347426, 0.648, (1.565, 58)),
    (-13.42832242, 0.05, None),
    (4129.910969, 0.628, (1.661, 20.4)),  # 10
    (18.530658, 0.372, None),
    (-7.243535019, 3.817, (1.565, 58)),
    (-2.592850156, 0.05, None),
    (2.968936109, 1.153, (1.661, 20.4)),
    (1.670069327, 1.0, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.414, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.253312e-03, 3.398044e-04, 1.13692e-05, -5.168602e-06),
    5: (0.0, -6.030777e-03, 4.914265e-04, -6.732066e-05, 1.335946e-06),
    6: (0.0, -2.602597e-03, -4.484766e-04, 1.772027e-05, -1.910603e-05),
    7: (0.0, -1.015339e-02, -4.346792e-04, 6.918318e-05, -1.437532e-05),
    8: (-50.0, -6.803e-03, -1.898055e-03, 2.285804e-04, -1.482606e-05),
    9: (18.73906, -1.290747e-03, -1.790949e-03, 3.203321e-04, -2.422894e-05),
    10: (-50.0, -1.035629e-02, -1.125479e-04, 7.22413e-05, -1.012852e-05),
    11: (-13.78096, -4.041872e-03, -1.28206e-04, 1.001941e-05, 1.103937e-10),
    12: (-23.81318, -1.491752e-03, 5.203381e-05, 8.022353e-06, -2.830216e-07),
    13: (-2.3411, -2.388974e-03, -2.123265e-05, -1.089346e-06, 1.828801e-07),
    14: (-5.380286, -1.223476e-03, -1.198723e-04, 5.190853e-06, -8.643538e-08),
    15: (-3.054417, -2.278114e-03, 4.648209e-05, -5.266812e-07, -6.123372e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11493737B2/embodiment-3")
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
