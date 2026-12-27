"""US9753254B2/embodiment-2: miniature camera lens, 4 elements, 7.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.03 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.055, 0.845, (1.544, 55.9)),  # 1
    (-10.207, 0.148, None),
    (INF, 0.243, None),  # 3: stop
    (-1.787, 0.25, (1.639, 23.5)),
    (-5.857, 1.352, None),  # 5
    (-19.681, 0.508, (1.639, 23.5)),
    (-4.867, 1.182, None),
    (4.826, 0.272, (1.544, 55.9)),
    (2.111, 0.4, None),
    (INF, 0.5, (1.517, 64.2)),  # 10
    (INF, 1.199, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.6497, 2.2976e-02, 9.7564e-04, 7.0973e-04, 1.1924e-04, -6.5203e-05, 0.0),
    2: (-24.566, 1.7781e-02, 1.3317e-03, -2.2433e-03, -4.9885e-04, 3.3772e-04, 0.0),
    4: (-1.0148, 3.7108e-01, -3.7797e-01, 2.9617e-01, -1.5239e-01, 3.5831e-02, 0.0),
    5: (-90.0, 2.8788e-01, -2.2844e-01, 1.2343e-01, -2.6923e-02, -1.1434e-02, 7.2199e-03),
    6: (-90.0, 5.4143e-03, -1.9638e-02, 7.7725e-04, -2.9101e-03, 3.178e-03, -1.471e-03),
    7: (-0.10287, -1.108e-02, -8.2367e-03, -5.3901e-03, 3.3907e-03, -8.5369e-04, -8.4646e-05),
    8: (-90.0, -1.2974e-01, 1.9217e-02, 3.2823e-03, -2.1164e-03, 6.1922e-04, -7.656e-05),
    9: (-12.325, -8.4553e-02, 1.7853e-02, 8.4532e-04, -1.2377e-03, 2.877e-04, -2.4626e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-2")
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
