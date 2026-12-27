"""US8817385B2/embodiment-4: miniature camera lens, 5 elements, 3.51 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.51 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.343, 0.569, (1.53, 55.8)),  # 1
    (16.67, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (2.592, 0.23, (1.634, 23.8)),
    (1.291, 0.315, None),  # 5
    (-23.529, 0.709, (1.53, 55.8)),
    (-0.898, 0.07, None),
    (-0.65, 0.268, (1.634, 23.8)),
    (-0.889, 0.481, None),
    (-3.26, 0.559, (1.53, 55.8)),  # 10
    (2.561, 0.4, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.43938, -2.2108e-02, 1.3926e-01, -5.3941e-01, 1.1985e+00, -1.2725e+00, 5.654e-01, 0.0),
    2: (-4.1491, -6.2253e-02, 2.582e-01, -9.8176e-02, -4.1454e-01, 3.7577e-01, 1.3727e-01, 0.0),
    4: (2.8248, -3.4621e-01, 6.0785e-01, -1.0654e+00, 7.6189e-01, 6.8276e-02, -9.9371e-01, 0.0),
    5: (-0.40068, -2.2116e-01, 5.0214e-01, -5.5689e-01, 1.6188e-01, 5.9894e-01, -8.1245e-01, 0.0),
    6: (-1.0, -6.2012e-02, -6.4822e-02, 3.8181e-01, -2.2094e-01, -1.3349e+00, 3.1465e+00, -1.9301e+00),
    7: (-0.24347, 4.9483e-01, -7.3728e-02, -1.033e-01, 1.6465e-01, -5.0452e-01, 1.5453e-01, 2.3884e-01),
    8: (-1.8842, 5.1531e-01, -5.9423e-01, 7.1729e-01, -8.4911e-01, 1.7205e-01, 2.6424e-01, -1.4581e-01),
    9: (-1.3842, 3.439e-01, -3.7925e-01, 1.8304e-01, 7.4322e-02, -7.4502e-02, -4.921e-02, 3.0015e-02),
    10: (-30.0, -2.5532e-01, 1.0374e-01, -6.6657e-02, -9.3439e-03, 3.406e-02, -1.9259e-02, 3.467e-03),
    11: (-18.809, -1.0789e-01, 4.3912e-02, -2.3616e-02, 7.0397e-03, -1.0756e-03, -2.345e-05, 2.6831e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817385B2/embodiment-4")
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
