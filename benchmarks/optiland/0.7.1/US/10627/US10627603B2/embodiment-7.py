"""US10627603B2/embodiment-7: miniature camera lens, 6 elements, 5.5 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.5 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.5, None),  # 1: stop
    (1.489, 0.465, (1.544, 55.9)),
    (3.067, 0.06, None),
    (2.971, 0.45, (1.544, 55.9)),
    (20.802, 0.135, None),  # 5
    (10.658, 0.2, (1.65, 21.4)),
    (2.419, 0.242, None),
    (8.449, 0.8, (1.639, 23.5)),
    (7.754, 0.735, None),
    (-110.405, 0.534, (1.544, 55.9)),  # 10
    (3.504, 0.099, None),
    (22.389, 0.633, (1.65, 21.5)),
    (-210.47, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.55, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19563, 3.2293e-03, 4.7964e-03, 2.2052e-03, -2.6719e-03, 1.7893e-03, 0.0, 0.0),
    3: (0.10768, 2.4776e-04, 5.2248e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.25973, 1.4843e-03, -3.9307e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (38.491, -8.101e-02, 2.1608e-01, -2.383e-01, 1.1538e-01, -1.8965e-03, -1.644e-02, 0.0),
    6: (-13.121, -2.8689e-01, 9.3265e-01, -1.2895e+00, 9.8672e-01, -3.7945e-01, 3.0635e-02, 0.0),
    7: (0.42886, -2.8466e-01, 9.9876e-01, -1.3318e+00, 1.2185e+00, -4.7198e-01, 0.0, 0.0),
    8: (-17.568, -1.0603e-01, 9.3315e-02, 2.4821e-01, -5.9227e-01, 6.3319e-01, -2.5402e-01, 0.0),
    9: (43.492, -5.1956e-02, 3.4678e-02, 5.1867e-02, -1.0436e-01, 1.144e-01, -5.1651e-02, 0.0),
    10: (66.0, -1.6745e-01, -3.599e-02, 6.0269e-02, -1.8115e-02, 7.506e-03, 3.0872e-03, -2.8765e-03),
    11: (1.2641, -1.3816e-01, 4.0642e-03, 4.0839e-02, -3.0003e-02, 1.0118e-02, -1.623e-03, 7.9074e-05),
    12: (90.0, -6.6488e-02, 2.6618e-02, 4.439e-02, -6.396e-02, 3.3717e-02, -8.4416e-03, 8.1133e-04),
    13: (86.951, -7.1296e-02, 2.8821e-02, 8.1632e-03, -1.2712e-02, 4.8191e-03, -8.423e-04, 5.7264e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10627603B2/embodiment-7")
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
