"""US11914106B2/embodiment-8: camera lens, 5 elements, 10.01 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.01 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.68, None),  # 1: stop
    (3.003, 1.476, (1.545, 56)),
    (-7.603, 0.147, None),
    (-3.237, 1.703, (1.584, 28.2)),
    (14.958, 0.123, None),  # 5
    (2.753, 0.706, (1.671, 19.5)),
    (2.227, 0.354, None),
    (12.645, 0.448, (1.671, 19.5)),
    (-43.752, 0.131, None),
    (7.121, 0.632, (1.671, 19.5)),  # 10
    (6.393, 1.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.947, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.62993, -3.6101e-03, -2.3788e-03, 1.509e-03, -7.7558e-04, 1.6837e-04, -1.6745e-05, 0.0),
    3: (-18.192, 1.9519e-02, -7.7529e-03, 3.9707e-03, -1.7613e-03, 3.3308e-04, -2.2409e-05, 0.0),
    4: (-1.5616, 5.7067e-02, -2.3009e-02, 9.2015e-03, -2.7153e-03, 4.2388e-04, -2.4486e-05, 0.0),
    5: (-50.0, 7.1156e-02, -4.6556e-02, 1.8718e-02, -1.6572e-03, -8.653e-04, 1.7838e-04, 0.0),
    6: (-4.6491, 1.5087e-02, -2.4217e-02, 7.423e-03, 1.943e-03, -1.4581e-03, 1.971e-04, 0.0),
    7: (-1.8353, -8.4992e-02, 4.1756e-02, -1.6656e-02, 2.1842e-03, -4.1664e-04, 1.0871e-04, 0.0),
    8: (1.4743, -9.3096e-02, 1.0806e-01, -5.1471e-02, 9.4105e-03, -3.3863e-03, 1.3992e-03, -1.7318e-04),
    9: (-29.094, -1.5304e-01, 2.8507e-01, -2.1324e-01, 9.3207e-02, -2.5175e-02, 3.8173e-03, -2.3969e-04),
    10: (-5.676, -1.4959e-01, 2.4051e-01, -2.2141e-01, 1.2215e-01, -3.8923e-02, 6.517e-03, -4.4128e-04),
    11: (-15.355, -3.913e-02, 2.8829e-02, -2.4762e-02, 1.3504e-02, -4.1306e-03, 6.5013e-04, -4.1226e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11914106B2/embodiment-8")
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
