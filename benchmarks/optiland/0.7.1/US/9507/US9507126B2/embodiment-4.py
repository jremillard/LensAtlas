"""US9507126B2/embodiment-4: miniature camera lens, 6 elements, 3.75 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (3.553, 0.536, (1.544, 55.9)),
    (-8.705, 0.03, None),
    (2.15, 0.356, (1.639, 23.5)),
    (1.312, 0.572, None),  # 5
    (5.001, 1.004, (1.544, 55.9)),
    (-3.322, 0.259, None),
    (-1.141, 0.39, (1.639, 23.5)),
    (-1.556, 0.03, None),
    (1.806, 0.497, (1.544, 55.9)),  # 10
    (2.531, 0.469, None),
    (1.875, 0.396, (1.639, 23.5)),
    (1.275, 0.55, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.8028, 4.8738e-03, -2.7187e-02, 3.5701e-02, -3.1913e-02, 1.4724e-02, -3.1989e-03, 0.0),
    3: (-68.551, -2.442e-03, 5.1257e-02, -7.0041e-02, 4.031e-02, -1.2744e-02, 1.3828e-03, 0.0),
    4: (-6.9276, -5.473e-02, 1.2146e-01, -1.3676e-01, 8.1557e-02, -2.8298e-02, 4.1282e-03, 0.0),
    5: (-3.5825, -1.8265e-02, 5.1118e-02, -3.8449e-02, 1.0835e-02, -9.2118e-04, -3.5107e-05, 0.0),
    6: (-85.234, 6.2719e-02, -9.9097e-02, 9.445e-02, -6.042e-02, 2.0188e-02, -2.578e-03, 0.0),
    7: (-27.091, -9.7205e-02, 6.6829e-02, -1.1242e-01, 1.1257e-01, -5.7183e-02, 1.4247e-02, -1.4035e-03),
    8: (-1.3694, 2.7087e-01, -3.8125e-01, 3.1211e-01, -1.3062e-01, 2.7996e-02, -2.4721e-03, 0.0),
    9: (-8.7288, -1.8232e-02, -8.9681e-02, 1.0527e-01, -4.7887e-02, 1.1137e-02, -1.0698e-03, 0.0),
    10: (-1.1653, 2.6201e-03, -4.621e-02, 2.0739e-02, -7.7998e-03, 1.6257e-03, -1.2185e-04, 0.0),
    11: (-37.048, 1.8179e-01, -1.3546e-01, 4.6526e-02, -9.6134e-03, 1.0797e-03, -5.0109e-05, 0.0),
    12: (-1.6952, -2.2537e-01, 6.7424e-02, -8.3253e-03, 1.1293e-03, -5.4396e-04, 1.1512e-04, -7.7869e-06),
    13: (-0.79306, -2.8397e-01, 1.1748e-01, -3.9992e-02, 9.8257e-03, -1.5457e-03, 1.3454e-04, -4.9308e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-4")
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
