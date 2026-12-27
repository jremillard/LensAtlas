"""US8964308B2/embodiment-6: miniature camera lens, 5 elements, 3.75 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.105, None),  # 1: stop
    (2.574, 0.98, (1.565, 58)),
    (-3.022, 0.042, None),
    (4.074, 0.23, (1.64, 23.3)),
    (1.635, 0.488, None),  # 5
    (-8.797, 0.474, (1.544, 55.9)),
    (-2.376, 0.275, None),
    (-0.831, 0.288, (1.64, 23.3)),
    (-1.038, 0.041, None),
    (2.426, 1.196, (1.544, 55.9)),  # 10
    (1.502, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.68741, -2.1093e-02, -8.6546e-03, -2.3588e-02, -1.6377e-02, 6.9756e-02, -6.004e-02, 0.0),
    3: (-12.927, -9.3989e-02, 8.6393e-02, -8.2388e-02, -1.0504e-02, 2.658e-02, -7.2912e-03, 0.0),
    4: (-58.663, -9.5962e-02, 1.2302e-01, 4.75e-03, -1.2047e-01, 4.993e-02, 4.0711e-03, 0.0),
    5: (-7.5406, -1.2656e-02, 1.5729e-03, 1.6174e-01, -2.5646e-01, 1.6011e-01, -4.3749e-02, 0.0),
    6: (-23.711, -7.1568e-02, -4.1632e-02, 4.6122e-03, 1.1784e-02, 1.4734e-02, 6.0069e-02, -4.7295e-02),
    7: (2.0783, -2.1091e-02, -2.859e-02, 2.3489e-02, 3.157e-02, -3.0253e-03, -7.5129e-05, -8.1514e-04),
    8: (-3.7948, -5.5449e-02, -1.5747e-02, 1.1964e-01, -4.7588e-02, -7.3243e-03, 2.745e-03, 7.5837e-04),
    9: (-0.78991, 1.5423e-01, -4.1442e-02, 2e-02, 9.3439e-03, -3.2197e-03, -2.5865e-03, 7.8274e-04),
    10: (-39.736, -1.2747e-01, 6.7716e-02, -4.1144e-02, 2.098e-02, -5.8996e-03, 8.2331e-04, -4.5463e-05),
    11: (-7.3465, -4.5932e-02, 1.9403e-02, -8.0358e-03, 2.2378e-03, -3.9023e-04, 3.6985e-05, -1.4264e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8964308B2/embodiment-6")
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
