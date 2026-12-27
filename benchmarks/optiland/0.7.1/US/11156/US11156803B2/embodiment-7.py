"""US11156803B2/embodiment-7: miniature camera lens, 6 elements, 3.14 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 3.14 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.281, None),  # 1: stop
    (1.189, 0.45, (1.545, 56.1)),
    (3.915, 0.074, None),
    (10.263, 0.22, (1.669, 19.4)),
    (3.263, 0.161, None),  # 5
    (INF, 0.044, None),
    (4.302, 0.285, (1.544, 56)),
    (8.372, 0.25, None),
    (24.414, 0.269, (1.566, 37.4)),
    (3.92, 0.21, None),  # 10
    (1.289, 0.394, (1.544, 56)),
    (5.168, 0.546, None),
    (-1.849, 0.35, (1.534, 55.9)),
    (4.495, 0.15, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.128, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.44043, -4.0894e-02, 1.088e-02, 2.4502e-02, -6.8113e-01, 1.4747e+00, -1.278e+00, 0.0, 0.0, 0.0),
    3: (-7.116, -2.1386e-01, 3.7596e-01, -4.6432e-01, 4.5396e-01, -4.4787e-01, 0.0, 0.0, 0.0, 0.0),
    4: (-22.204, -3.2019e-01, 9.3834e-01, -1.1221e+00, 8.3009e-01, -2.6091e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-31.559, -6.2355e-02, 6.2646e-01, -1.1864e-01, -1.6142e+00, 3.3612e+00, -1.445e+00, 0.0, 0.0, 0.0),
    7: (16.229, -2.9098e-01, 5.451e-02, -4.5059e-01, 1.6396e+00, -4.4017e+00, 4.2309e+00, 0.0, 0.0, 0.0),
    8: (60.377, -1.7145e-01, -6.4545e-01, 4.5324e+00, -1.9807e+01, 4.8869e+01, -6.949e+01, 5.2484e+01, -1.5858e+01, 0.0),
    9: (-50.0, -4.6927e-01, 1.1972e+00, -2.9639e+00, 4.94e+00, -5.2429e+00, 3.1308e+00, -7.8542e-01, 0.0, 0.0),
    10: (-4.857, -9.1126e-01, 1.9538e+00, -3.4635e+00, 4.3782e+00, -3.3738e+00, 1.4946e+00, -3.5018e-01, 3.3499e-02, 0.0),
    11: (-5.9641, -2.315e-01, 1.6657e-01, -1.1783e-01, 3.4486e-02, -2.6557e-02, 3.5363e-02, -1.8359e-02, 4.0706e-03, -3.3245e-04),
    12: (0.0, -2.14e-02, -2.6248e-01, 5.5862e-01, -5.9102e-01, 3.6793e-01, -1.4056e-01, 3.2243e-02, -4.0562e-03, 2.1425e-04),
    13: (-1.1446, -3.4817e-01, 3.0344e-01, 5.0653e-02, -1.6486e-01, 9.1366e-02, -2.5559e-02, 4.0124e-03, -3.3734e-04, 1.1852e-05),
    14: (-65.908, -2.2286e-01, 1.7466e-01, -6.2655e-02, 2.0043e-03, 5.9405e-03, -2.1337e-03, 3.5076e-04, -2.9167e-05, 9.911e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
