"""US10545315B2/embodiment-9: miniature camera lens, 5 elements, 9 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.807, None),  # 1: stop
    (2.738, 1.284, (1.511, 56.8)),
    (-8.518, 0.306, None),
    (-2.918, 1.0, (1.634, 23.8)),
    (-18.868, 0.394, None),  # 5
    (4.429, 1.508, (1.66, 20.4)),
    (134.307, 0.34, None),
    (-3.054, 0.469, (1.65, 21.5)),
    (-8.371, 0.76, None),
    (-7.692, 0.656, (1.559, 40.4)),  # 10
    (-89.593, 1.41, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.882, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18406, -2.6161e-03, 1.0647e-04, -4.7111e-04, 1.9887e-04, -4.3517e-05, 2.2783e-06, 0.0),
    3: (-36.574, 1.1277e-02, -4.0369e-03, 1.7179e-03, -6.0016e-04, 8.4118e-05, -2.4799e-06, 0.0),
    4: (0.62547, 7.7195e-02, -2.6627e-02, 9.9047e-03, -2.6124e-03, 3.9878e-04, -2.1904e-05, 0.0),
    5: (-16.772, 5.7841e-02, -2.3758e-02, 9.9296e-03, -3.0119e-03, 5.8673e-04, -5.1416e-05, 0.0),
    6: (-3.1624, -9.3268e-04, -9.1633e-03, 4.2294e-03, -8.9168e-04, 8.6734e-05, -8.129e-06, 0.0),
    7: (-65.735, -5.0116e-02, 4.9886e-03, 6.3177e-03, -3.6171e-03, 7.6489e-04, -6.1604e-05, 0.0),
    8: (-26.005, -2.8978e-03, 6.114e-02, -8.3143e-02, 5.732e-02, -2.3824e-02, 5.4925e-03, -5.3732e-04),
    9: (2.2654, 1.5384e-01, -2.2486e-02, -1.3624e-02, 7.8498e-03, -2.8277e-03, 9.8286e-04, -1.6156e-04),
    10: (-97.075, -2.4496e-02, 3.6873e-02, -6.7218e-02, 6.2703e-02, -3.2703e-02, 8.8816e-03, -9.8464e-04),
    11: (12.138, -2.1601e-02, 1.0481e-02, -1.7885e-02, 1.3157e-02, -5.2381e-03, 1.0679e-03, -8.8984e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-9")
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
