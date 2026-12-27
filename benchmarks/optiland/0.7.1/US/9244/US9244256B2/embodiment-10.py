"""US9244256B2/embodiment-10: miniature camera lens, 5 elements, 2.23 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.23 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.059, None),  # 1: stop
    (1.567, 0.281, (1.57, 57)),
    (1.86, 0.084, None),
    (1.711, 0.2, (1.66, 20)),
    (1.557, 0.113, None),  # 5
    (4.771, 0.574, (1.57, 57)),
    (-1.203, 0.429, None),
    (-0.314, 0.245, (1.66, 20)),
    (-0.524, 0.05, None),
    (0.965, 0.621, (1.54, 59)),  # 10
    (2.123, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (4.4056, -1.9631e-01, 2.9566e-01, -2.4934e+00, 6.088e+00, -1.5759e+01, 2.0932e+01, -1.0994e+01),
    3: (-21.578, -6.8799e-02, 3.2622e-01, -1.5943e+00, 1.5227e+00, -5.4829e+00, 3.1964e+00, -2.3009e+00),
    4: (-39.409, -1.0971e-01, -2.2118e+00, 9.9105e+00, -3.0836e+01, 4.6295e+01, -4.9792e+01, 1.6725e+01),
    5: (-10.596, -4.8735e-01, 2.6439e-01, -6.8266e-02, -2.0989e+00, 3.2044e+00, -5.7311e+00, 5.0065e+00),
    6: (31.781, -3.2441e-01, 1.2304e-01, -2.6129e+00, 9.3494e+00, -1.8141e+01, 1.7754e+01, -8.0636e+00),
    7: (-5.6826, -4.6199e-01, 4.0863e-01, -1.5058e+00, 2.3853e+00, -1.5706e+00, -7.8929e-01, 1.8075e+00),
    8: (-1.7837, 1.892e-01, -2.0424e+00, -2.1459e+00, 3.0699e+01, -7.5e+01, 7.7224e+01, -2.9107e+01),
    9: (-1.2, 1.1925e+00, -3.6845e+00, 5.615e+00, -3.3381e+00, -9.3155e-01, 1.9507e+00, -5.9756e-01),
    10: (-3.3716, -7.3764e-02, 8.1574e-02, -2.7659e-01, 3.3835e-01, -2.0858e-01, 6.2582e-02, -7.168e-03),
    11: (-90.0, 4.4864e-01, -7.1997e-01, 5.7691e-01, -2.802e-01, 8.0845e-02, -1.2806e-02, 8.6503e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-10")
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
