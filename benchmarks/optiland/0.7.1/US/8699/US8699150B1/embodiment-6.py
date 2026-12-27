"""US8699150B1/embodiment-6: miniature camera lens, 5 elements, 1.12 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.12 / 3.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.52, 0.676, (1.542, 62.9)),  # 1
    (0.882, 1.479, None),
    (-4.336, 1.123, (1.65, 21.4)),
    (-2.471, 0.604, None),
    (INF, 0.244, None),  # 5: stop
    (3.446, 1.292, (1.544, 55.9)),
    (-0.858, 0.097, None),
    (-1.288, 0.525, (1.633, 23.4)),
    (4.651, 0.103, None),
    (-2.725, 1.015, (1.535, 55.7)),  # 10
    (-1.14, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 1.368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-90.0, 8.5577e-04, 1.3485e-05, -3.1136e-10, 0.0, 0.0),
    2: (-0.68414, -1.3313e-01, 5.1249e-02, -2.2369e-02, 0.0, 0.0),
    3: (-15.955, -8.0117e-02, 1.7131e-02, 8.4255e-03, -3.4391e-03, 0.0),
    4: (-8.4773, -6.9567e-02, 5.687e-02, -2.1411e-02, 2.1162e-03, 0.0),
    6: (-75.268, 2.4258e-01, -5.0229e-01, 6.7375e-01, -3.0405e-01, -4.4773e-07),
    7: (-5.1478, -4.9406e-01, 7.0498e-01, -7.4857e-01, 3.7206e-01, 0.0),
    8: (-9.5569, -6.9637e-01, 7.9094e-01, -8.0455e-01, 5.7792e-01, -1.491e-01),
    9: (8.7191, -1.6546e-01, 1.5494e-01, -1.0524e-01, 3.5987e-02, -5.624e-03),
    10: (-80.506, 1.5605e-01, -7.3179e-02, 1.4619e-02, 1.1129e-03, -1.0167e-03),
    11: (-2.861, 8.4597e-03, -1.1474e-02, 3.7886e-02, -1.6067e-02, 1.889e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8699150B1/embodiment-6")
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
