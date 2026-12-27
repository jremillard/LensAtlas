"""US11194127B2/embodiment-2: wide-angle lens, 6 elements, 1.82 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.82 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.56, 0.877, (1.544, 56)),  # 1
    (-88.329, 0.307, None),
    (2.535, 0.301, (1.68, 18.4)),
    (2.883, 0.367, None),
    (INF, -0.023, None),  # 5: stop
    (3.276, 0.717, (1.544, 56)),
    (-1.124, 0.049, None),
    (3.966, 0.25, (1.68, 18.4)),
    (1.681, 0.616, None),
    (-2.369, 0.815, (1.544, 56)),  # 10
    (-0.676, 0.03, None),
    (1.361, 0.34, (1.582, 30.2)),
    (0.508, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.187, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.07975, 1.3703e-01, -5.6278e-02, 2.126e-02, -5.6311e-03, 9.6405e-04, -9.3491e-05, 0.0),
    2: (-90.0, 1.4488e-01, 2.6053e-01, -7.3392e-01, 1.1878e+00, -9.5772e-01, 3.3149e-01, 3.8879e-06),
    3: (-0.54669, -3.0275e-02, 2.8305e-01, -4.3159e-01, 1.762e-01, 0.0, 0.0, 0.0),
    4: (-44.843, 1.9148e-01, 1.136e-01, -7.31e-01, 7.1989e-01, 0.0, 0.0, 0.0),
    6: (23.575, -9.3754e-02, -3.1824e-01, 2.1695e-01, -2.4833e+00, 0.0, 0.0, 0.0),
    7: (0.11082, -2.0388e-01, 2.0903e+00, -1.0596e+01, 3.3593e+01, -6.9516e+01, 7.9045e+01, -3.8315e+01),
    8: (-0.58085, -6.0924e-01, 2.0708e+00, -7.0148e+00, 1.5789e+01, -2.223e+01, 1.6081e+01, -4.4115e+00),
    9: (-1.4865, -4.2104e-01, 8.7347e-01, -1.6685e+00, 2.4759e+00, -2.5056e+00, 1.4525e+00, -3.5358e-01),
    10: (1.5222, 1.4602e-01, -2.004e-01, 3.5395e-01, -3.8121e-01, 2.4531e-01, -8.4315e-02, 1.2002e-02),
    11: (-1.6321, 3.6808e-01, -7.0827e-01, 7.0108e-01, -3.6792e-01, 1.1022e-01, -1.8301e-02, 1.3282e-03),
    12: (-45.93, -1.1214e-01, -1.0364e-01, 9.7793e-02, -3.0794e-02, 4.6628e-03, -3.2976e-04, 7.719e-06),
    13: (-5.0384, -1.5285e-01, 8.7878e-02, -3.9413e-02, 1.1568e-02, -2.103e-03, 2.1266e-04, -8.9904e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194127B2/embodiment-2")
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
