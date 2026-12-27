"""US9507126B2/embodiment-6: miniature camera lens, 6 elements, 4.14 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.14 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.426, None),  # 1: stop
    (2.037, 0.788, (1.544, 55.9)),
    (7.177, 0.13, None),
    (2.953, 0.24, (1.639, 23.5)),
    (1.926, 0.356, None),  # 5
    (5.425, 0.801, (1.544, 55.9)),
    (-4.686, 0.223, None),
    (-1.211, 0.405, (1.639, 23.5)),
    (-2.013, 0.05, None),
    (1.856, 0.531, (1.544, 55.9)),  # 10
    (5.951, 0.509, None),
    (3.209, 0.368, (1.544, 55.9)),
    (1.429, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.392, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.43673, -6.3654e-03, -1.4976e-02, 3.7799e-02, -5.1151e-02, 3.0701e-02, -7.6086e-03, 0.0),
    3: (-82.003, -9.8283e-02, 1.6562e-01, -1.6904e-01, 9.4078e-02, -3.1593e-02, 4.4419e-03, 0.0),
    4: (-61.939, -9.1635e-02, 6.1979e-02, 4.8808e-02, -1.0683e-01, 6.0641e-02, -1.1772e-02, 0.0),
    5: (-27.192, 1.1617e-01, -3.1879e-01, 5.7737e-01, -5.5052e-01, 2.6645e-01, -4.9708e-02, 0.0),
    6: (-85.234, -6.3146e-04, -4.6621e-02, 7.9843e-04, 4.8951e-02, -5.9686e-02, 2.1061e-02, 0.0),
    7: (-8.9837, -2.6394e-02, -3.5742e-02, -4.6971e-02, 7.6497e-02, -3.7164e-02, 6.863e-03, -3.306e-04),
    8: (-1.072, 2.2887e-01, -3.228e-01, 2.3993e-01, -7.6319e-02, 7.8181e-03, 3.4769e-04, 0.0),
    9: (-7.8423, -6.3708e-02, -4.8315e-02, 8.4326e-02, -4.2018e-02, 9.242e-03, -6.4952e-04, 0.0),
    10: (-4.3488, -5.5826e-03, -4.0364e-02, 1.9484e-02, -5.8383e-03, 1.3587e-04, 1.389e-04, 0.0),
    11: (-37.048, 1.2716e-01, -1.5096e-01, 7.9437e-02, -2.6545e-02, 4.7864e-03, -3.426e-04, 0.0),
    12: (-0.53596, -2.4043e-01, 4.4554e-02, 1.1472e-02, -8.4966e-03, 2.3123e-03, -3.0687e-04, 1.5788e-05),
    13: (-0.92705, -2.8723e-01, 1.3317e-01, -4.9817e-02, 1.3359e-02, -2.2304e-03, 2.0215e-04, -7.538e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9507126B2/embodiment-6")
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
