"""US12306465B2/embodiment-1: miniature camera lens, 5 elements, 7.2 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.2 / 1.49

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.04, None),  # 1: stop
    (5.0735, 1.182, (1.544, 56)),
    (15.0961, 1.675, None),
    (-4.094, 2.2, (1.686, 18.4)),
    (-9.0412, 0.495, None),  # 5
    (4.0896, 2.9, (1.744, 44.8)),
    (-14.7341, 0.08, None),
    (-8.8752, 2.14, (1.744, 44.8)),
    (-3.8569, 0.294, None),
    (-3.3891, 0.5, (1.669, 19.5)),  # 10
    (10.1976, 0.75, None),
    (INF, 1.553, (1.517, 64.2)),
    (INF, 0.275, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (1.36233, -5.22944e-04, 3.35889e-05, -8.61267e-06, -5.80182e-07, 0.0),
    3: (3.30213, 2.17221e-03, 5.19009e-05, -1.1139e-06, -1.64723e-06, 0.0),
    4: (0.737851, 1.11821e-02, -7.64336e-04, 5.5924e-05, -1.10579e-06, 0.0),
    5: (-9.5829, 3.61571e-04, -1.43893e-04, 4.37979e-06, -3.06043e-08, 0.0),
    6: (-0.63602, -2.52127e-03, 6.43877e-05, -7.1284e-06, -5.42391e-08, 0.0),
    7: (3.74816, 1.38451e-04, -2.86022e-05, -9.63938e-07, -2.70136e-08, 0.0),
    8: (-14.755, 1.3083e-03, 6.18647e-05, -2.64509e-06, -2.30979e-08, 0.0),
    9: (-8.85363, 2.51155e-03, -4.67159e-05, -2.56676e-06, 1.14017e-07, 0.0),
    10: (-8.57687, -3.30949e-03, 4.36369e-04, -4.04854e-07, -1.30023e-06, 5.64343e-08),
    11: (2.53039, -1.52152e-03, 6.04991e-04, 1.23911e-05, -6.79964e-08, -6.8e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12306465B2/embodiment-1")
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
