"""US10324272B2/embodiment-3: miniature camera lens, 7 elements, 5.75 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.75 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.55, None),  # 1: stop
    (1.675, 1.031, (1.544, 55.9)),
    (-89.251, 0.112, None),
    (13.253, 0.22, (1.639, 23.5)),
    (2.867, 0.259, None),  # 5
    (19.803, 0.412, (1.544, 55.9)),
    (7.902, 0.132, None),
    (-108.983, 0.582, (1.66, 20.4)),
    (29.211, 0.05, None),
    (13.49, 1.328, (1.514, 56.8)),  # 10
    (-15.441, 0.489, None),
    (-78.014, 0.374, (1.514, 56.8)),
    (2.969, 0.084, None),
    (16.547, 0.606, (1.66, 20.4)),
    (14.159, 0.2, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.155, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.092782, 8.7125e-03, -5.4834e-03, 1.4027e-02, -9.605e-03, 3.6229e-03, 0.0, 0.0),
    3: (-90.0, -5.3104e-03, -2.0525e-03, 1.9304e-01, -3.3362e-01, 2.3879e-01, -6.5074e-02, 0.0),
    4: (-73.778, -9.9997e-02, 1.9632e-01, 1.367e-01, -5.4887e-01, 4.7763e-01, -1.4801e-01, 0.0),
    5: (-6.9228, -6.0818e-02, 2.9494e-01, -5.7259e-02, -1.3003e-01, 8.1992e-02, 0.0, 0.0),
    6: (-23.179, -4.4294e-02, 7.364e-02, 1.1698e-01, -2.4088e-01, 1.5426e-01, -4.6144e-02, 0.0),
    7: (21.975, -3.0941e-02, 2.9239e-02, 5.9661e-02, -1.3272e-01, 7.6131e-02, -2.088e-02, 0.0),
    8: (-90.0, -2.6123e-02, 1.1241e-02, 4.7749e-03, -4.2512e-03, 0.0, 0.0, 0.0),
    9: (-90.0, -6.7893e-03, -6.0032e-04, 4.2243e-04, 3.7237e-03, 0.0, 0.0, 0.0),
    10: (-73.255, -1.3151e-02, -2.2157e-03, 3.6867e-03, 1.2106e-03, 0.0, 0.0, 0.0),
    11: (60.976, -3.7885e-02, 5.0093e-03, 1.6701e-03, 3.0316e-05, 0.0, 0.0, 0.0),
    12: (-90.0, -1.6601e-01, -3.2044e-02, 8.0621e-02, -3.4754e-02, 3.1866e-03, 1.553e-03, -3.5289e-04),
    13: (0.32526, -1.8399e-01, 3.9624e-02, 3.1846e-02, -2.7449e-02, 8.8473e-03, -1.3762e-03, 8.5499e-05),
    14: (56.045, -9.8927e-02, 9.2516e-02, -4.9314e-02, 1.3963e-02, -2.3311e-03, 2.2457e-04, -9.2682e-06),
    15: (-90.0, -8.3537e-02, 6.9279e-02, -3.2218e-02, 8.0566e-03, -1.1653e-03, 9.2499e-05, -3.0202e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10324272B2/embodiment-3")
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
