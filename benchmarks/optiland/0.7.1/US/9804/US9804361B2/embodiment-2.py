"""US9804361B2/embodiment-2: miniature camera lens, 4 elements, 1.476 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.476 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-71.17320171, 0.543, (1.544, 56.09)),  # 1
    (2.004857898, 2.004, None),
    (2.511953655, 1.97, (1.642, 22.46)),
    (4.261245264, 0.36, None),
    (INF, 0.214, None),  # 5: stop
    (4.483300468, 1.6, (1.544, 56.09)),
    (-0.802964898, 0.267, None),
    (-0.565824898, 0.687, (1.642, 22.46)),
    (-0.851119115, 0.025, None),
    (INF, 0.7, (1.517, 64.13)),  # 10
    (INF, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (90.0, 1.989971e-03, 2.221009e-05, -3.516177e-06, 9.10112e-08),
    2: (-0.6, -2.638123e-02, 2.741218e-03, -1.731701e-04, -2.720129e-06),
    3: (0.1443372, -1.404343e-02, 2.517781e-03, -5.397262e-04, 3.267399e-05),
    4: (-39.04987, 7.950973e-02, 1.919216e-02, -3.798488e-02, 2.555043e-02),
    6: (-64.77464, 5.664874e-02, -3.199162e-02, 1.253943e-02, -1.402971e-03),
    7: (-2.683998, -9.928432e-03, 4.555401e-02, -7.260194e-02, 2.036139e-02),
    8: (-2.077862, 9.165974e-02, -2.324906e-02, -2.539786e-02, 6.510477e-03),
    9: (-1.779174, 2.571165e-02, 2.763049e-03, 6.910701e-04, -2.631213e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9804361B2/embodiment-2")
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
