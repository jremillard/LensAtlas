"""US9151931B1/embodiment-9: miniature camera lens, 5 elements, 4.26 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.26 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.308, None),  # 1: stop
    (1.64, 0.505, (1.544, 55.9)),
    (44.874, 0.102, None),
    (17.007, 0.241, (1.64, 23.3)),
    (2.765, 0.475, None),  # 5
    (-8.902, 0.751, (1.53, 55.8)),
    (-10.33, 0.338, None),
    (2.29, 0.392, (1.544, 55.9)),
    (INF, 0.955, None),
    (-2.519, 0.428, (1.53, 55.8)),  # 10
    (5.636, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.268, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.32741, 2.8699e-04, 6.5559e-03, 1.2051e-04, 4.6752e-03, 6.5874e-03, 4.1758e-03, -9.2822e-03),
    3: (-1.0, 3.3699e-03, 1.8296e-02, 1.0272e-02, -1.1594e-02, -1.2557e-03, -9.0489e-03, -1.1984e-02),
    4: (-1.0, -2.6296e-02, 6.1647e-02, -2.2649e-02, -4.3108e-02, 2.5452e-03, 1.52e-02, -2.6291e-02),
    5: (1.5555, -3.9374e-03, 6.4789e-02, -1.3981e-02, -2.8004e-03, -1.263e-03, -9.435e-03, 1.7799e-02),
    6: (12.505, -1.2729e-01, 1.293e-01, -2.286e-01, 1.0725e-01, 1.6053e-01, -2.4388e-01, 1.0223e-01),
    7: (24.551, -2.7046e-01, 2.5622e-01, -3.7035e-01, 3.8367e-01, -2.4617e-01, 8.4044e-02, -1.1443e-02),
    8: (-8.0026, -6.5216e-02, 7.306e-02, -1.044e-01, 7.3587e-02, -3.1191e-02, 7.3414e-03, -7.2716e-04),
    9: (0.0, 4.5282e-02, -3.0939e-03, -1.9231e-02, 1.0761e-02, -2.5984e-03, 3.0454e-04, -1.4356e-05),
    10: (-0.29051, -5.4318e-02, 3.5047e-02, -3.9087e-03, -6.0924e-04, 2.0493e-04, -2.0228e-05, 7.2343e-07),
    11: (2.0369, -6.5725e-02, 2.1209e-02, -5.9471e-03, 1.0318e-03, -1.1884e-04, 8.9608e-06, -3.1145e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9151931B1/embodiment-9")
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
