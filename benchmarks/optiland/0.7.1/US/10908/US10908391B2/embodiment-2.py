"""US10908391B2/embodiment-2: miniature camera lens, 4 elements, 2.02 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 2.02 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.277, None),  # 1: stop
    (0.93, 0.174, (1.961, 20.7)),
    (0.833, 0.232, None),
    (1.841, 0.664, (1.649, 18.4)),
    (-21.146, 0.259, None),  # 5
    (-1.991, 0.316, (1.649, 18.4)),
    (-1.405, 0.01, None),
    (1.177, 0.39, (1.649, 18.4)),
    (1.075, 0.5, None),
    (INF, 0.11, (1.508, 64.2)),  # 10
    (INF, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3716, 5.7168e-02, -4.2714e-01, 1.2744e+00, -2.6259e+00, 2.3921e+00, -9.4825e-01, 0.0),
    3: (-4.0113, 6.0659e-01, -1.6125e+00, 3.5274e+00, -5.8936e+00, 5.102e+00, -1.74e+00, 0.0),
    4: (1.6536, -1.3046e-01, 7.004e-02, -6.4117e-01, 1.1731e+00, -8.2688e-01, 1.9932e-01, 0.0),
    5: (71.331, -1.2019e-01, -2.3587e-01, -3.5215e-01, 1.843e+00, -2.1526e+00, 8.2778e-01, 0.0),
    6: (1.0634, 4.7753e-01, -1.02e+00, -7.3678e-01, 8.4256e+00, -1.4129e+01, 9.932e+00, -2.6671e+00),
    7: (-0.60298, 3.8914e-01, -1.798e+00, 5.8336e+00, -1.1188e+01, 1.502e+01, -1.1108e+01, 3.1898e+00),
    8: (-0.66801, -4.872e-01, -2.0756e-01, 1.2576e+00, -2.3246e+00, 2.4389e+00, -1.4442e+00, 3.5353e-01),
    9: (-8.194, 2.4104e-01, -1.1667e+00, 2.0742e+00, -2.2083e+00, 1.401e+00, -4.9069e-01, 7.2583e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908391B2/embodiment-2")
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
