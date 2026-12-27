"""US11988812B2/example-1: miniature camera lens, 8 elements, 3.87 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2228, None),  # 1: stop
    (2.5672, 0.3886, (1.59, 68.3)),
    (4.6537, 0.2069, None),
    (14.0343, 0.3559, (1.49, 70.3)),
    (-6.5596, 0.1, None),  # 5
    (3.7924, 0.2, (1.76, 27.6)),
    (2.2056, 0.3244, None),
    (-6.6682, 0.6815, (1.62, 60.3)),
    (-1.7869, 0.1, None),
    (-5.4015, 0.4047, (1.69, 50.5)),  # 10
    (-6.2993, 0.1, None),
    (2.2934, 0.2, (1.7, 30.3)),
    (2.0014, 0.8813, None),
    (4.0554, 0.3037, (1.55, 56.1)),
    (8.7342, 0.6008, None),  # 15
    (-4.25, 0.2, (1.65, 44.7)),
    (3.6956, 0.2024, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.0811, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.512, -1.028e-02, 2.7364e-02, -1.4701e-01, 4.3095e-01, -7.5024e-01, 8.0456e-01, -5.218e-01, 1.8752e-01, -2.879e-02),
    3: (4.1873, -2.371e-02, -9.374e-02, 4.1107e-01, -1.1358e+00, 2.0098e+00, -2.2577e+00, 1.5581e+00, -6.0392e-01, 1.0062e-01),
    4: (80.0, -5.695e-02, -6.485e-02, 1.065e-01, -2.2168e-01, 4.826e-01, -6.9405e-01, 5.8947e-01, -2.7196e-01, 5.2854e-02),
    5: (-28.7651, -5.436e-02, -1.2379e-01, 2.9279e-01, -2.998e-01, 4.6144e-02, 2.2996e-01, -2.5776e-01, 1.1707e-01, -2.015e-02),
    6: (2.4813, -1.6956e-01, -1.0788e-01, 2.4918e-01, -5.199e-02, -5.2328e-01, 9.0138e-01, -6.9936e-01, 2.7324e-01, -4.376e-02),
    7: (-0.1677, -1.4037e-01, -7.611e-02, 2.8774e-01, -4.1699e-01, 3.5529e-01, -1.9303e-01, 6.836e-02, -1.476e-02, 1.475e-03),
    8: (-1.1205, 7.361e-03, -3e-04, -3.025e-02, 8.1011e-02, -9.145e-02, 3.8366e-02, 2.982e-03, -6.32e-03, 1.222e-03),
    9: (0.0039, -2.95e-03, 7.008e-02, -1.1262e-01, 1.1892e-01, -7.305e-02, 2.1871e-02, -6e-04, -1.16e-03, 1.75e-04),
    10: (-1.1101, -4.83e-02, 8.1461e-02, -1.1878e-01, 1.2531e-01, -9.108e-02, 4.3698e-02, -1.314e-02, 2.249e-03, -1.7e-04),
    11: (-5.6816, -7.492e-02, 3.9225e-02, -4.952e-02, 4.9562e-02, -3.357e-02, 1.5254e-02, -4.57e-03, 8.29e-04, -6.9e-05),
    12: (0.3333, -1.2218e-01, 4.525e-02, -6.694e-02, 5.8834e-02, -3.082e-02, 1.0115e-02, -2.22e-03, 3.3e-04, -2.6e-05),
    13: (-0.0413, -1.2002e-01, 4.8185e-02, -6.339e-02, 5.613e-02, -3.024e-02, 9.981e-03, -2.02e-03, 2.33e-04, -1.2e-05),
    14: (-7.28, -1.694e-02, -2.375e-02, 2.6262e-02, -3.251e-02, 2.3502e-02, -1.064e-02, 2.993e-03, -4.8e-04, 3.43e-05),
    15: (7.3945, 1.3438e-02, -2.155e-02, 1.0266e-02, -3.27e-03, 7.62e-04, -1.4e-04, 1.72e-05, -1.3e-06, 3.94e-08),
    16: (-0.1107, -8.186e-02, 5.2793e-02, -1.015e-02, 1.07e-04, 2.63e-04, -4.6e-05, 3.7e-06, -1.5e-07, 2.38e-09),
    17: (-21.6593, -5.024e-02, 2.4566e-02, -6.45e-03, 8.23e-04, -2.6e-05, -7.1e-06, 1.06e-06, -6e-08, 1.25e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11988812B2/example-1")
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
