"""US9417434B1/embodiment-1: miniature camera lens, 6 elements, 3.33 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.33 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.037, None),  # 1: stop
    (1.298, 0.429, (1.544, 55.9)),
    (10.047, 0.186, None),
    (8.553, 0.249, (1.65, 21.4)),
    (2.343, 0.272, None),  # 5
    (2.029, 0.407, (1.544, 55.9)),
    (8.454, 0.324, None),
    (-0.599, 0.274, (1.544, 55.9)),
    (-0.671, 0.081, None),
    (2.714, 0.594, (1.65, 21.4)),  # 10
    (1.394, 0.15, None),
    (-3.76, 0.482, (1.544, 55.9)),
    (-3.097, 0.2, None),
    (INF, 0.248, (1.517, 64.2)),
    (INF, 0.129, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.23417, -2.6809e-02, -8.9153e-02, -1.1465e-01, -1.4576e-01, 1.0344e-01, -1.1003e+00),
    3: (-1.0, -1.4039e-01, -1.1661e-01, -2.077e-01, -7.7714e-02, 3.6052e-01, -8.0358e-01),
    4: (40.607, -1.858e-01, 3.4828e-01, -3.1403e-01, 1.054e-01, 6.1723e-01, -5.479e-01),
    5: (-20.585, -1.5143e-02, 3.2803e-01, -1.1208e-01, 1.962e-01, 1.1324e-01, 5.7873e-02),
    6: (-1.0, -2.379e-01, -1.87e-02, -1.0978e-01, 4.1248e-02, 3.4111e-02, -1.3379e-01),
    7: (-50.0, -2.8124e-02, -2.8135e-01, 4.7751e-02, 2.7421e-02, -1.044e-01, 6.8073e-02),
    8: (-3.0777, 1.9865e-01, -4.9785e-01, 4.2663e-01, -3.1365e-01, 2.4799e-01, -8.2421e-02),
    9: (-3.0984, 1.3513e-01, -2.0956e-01, 1.8194e-01, -4.9021e-02, -1.1928e-02, 1.3784e-02),
    10: (1.8411, -4.4433e-01, 2.1178e-01, -7.8289e-02, -3.5234e-02, -4.1747e-02, 4.2197e-02),
    11: (-22.529, -2.239e-01, 9.3984e-02, -1.1078e-02, -2.709e-02, 1.544e-02, -2.3749e-03),
    12: (-5.7341, 8.6937e-03, 1.6553e-02, -1.4806e-02, 1.4966e-03, 1.1518e-03, -2.2148e-04),
    13: (-90.0, 3.5074e-02, -7.759e-03, -2.6024e-03, 3.9171e-04, -1.8004e-04, 4.0802e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417434B1/embodiment-1")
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
