"""US10310229B2/embodiment-7: miniature camera lens, 6 elements, 4.11 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.11 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.903, 0.312, (1.544, 55.9)),  # 1
    (2.411, 0.148, None),
    (1.917, 0.52, (1.544, 55.9)),
    (-18.437, -0.015, None),
    (INF, 0.036, None),  # 5: stop
    (4.588, 0.231, (1.671, 19.3)),
    (2.001, 0.446, None),
    (154.168, 0.33, (1.671, 19.3)),
    (INF, 0.405, None),
    (-95.716, 0.335, (1.671, 19.3)),  # 10
    (INF, 0.321, None),
    (2.06, 0.698, (1.534, 55.9)),
    (1.44, 0.32, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.70004, -3.8631e-02, -1.2883e-02, -3.771e-02, 4.2935e-02, -1.5479e-02, 2.0156e-03, 0.0),
    2: (-1.8431, -7.861e-02, -5.8774e-02, 6.5587e-02, 1.1654e-02, -2.8652e-02, 8.9222e-03, 0.0),
    3: (-1.2802, -2.3103e-02, 2.877e-04, -1.0018e-01, 2.9486e-01, -2.6262e-01, 8.086e-02, 0.0),
    4: (-89.099, 3.9961e-02, -1.7251e-01, 3.326e-01, -3.5895e-01, 1.8972e-01, -3.4371e-02, 0.0),
    6: (3.7476, -1.4098e-02, -3.3267e-02, 2.5473e-01, -3.9743e-01, 2.6193e-01, -5.5213e-02, 0.0),
    7: (-12.32, 1.3733e-01, -9.5194e-02, 1.8029e-01, -1.3519e-01, -1.36e-02, 6.7069e-02, 0.0),
    8: (-77.796, -7.7644e-02, -3.4202e-02, 1.8806e-01, -4.066e-01, 4.6594e-01, -2.4331e-01, 3.654e-02),
    9: (20.0, -6.4303e-02, -7.3951e-02, 1.7959e-01, -2.3897e-01, 1.7117e-01, -4.6347e-02, 0.0),
    10: (-49.995, -5.1773e-02, -6.0762e-02, 2.822e-01, -7.6848e-01, 8.8495e-01, -5.0136e-01, 1.0963e-01),
    11: (-1.0, -2.1834e-01, 4.1725e-01, -5.6025e-01, 4.292e-01, -1.9685e-01, 4.8688e-02, -4.8599e-03),
    12: (-19.536, -2.003e-01, 1.0683e-01, -3.2315e-02, 5.9631e-03, -6.4445e-04, 3.7094e-05, -8.7591e-07),
    13: (-6.5577, -8.8063e-02, 3.4338e-02, -1.0155e-02, 1.8551e-03, -1.9026e-04, 8.1158e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310229B2/embodiment-7")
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
