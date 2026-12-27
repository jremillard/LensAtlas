"""US10288845B2/embodiment-5: camera lens, 5 elements, 11.99 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 11.99 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.057, 2.332, (1.545, 56)),  # 1
    (-13.27, -0.084, None),
    (INF, 0.125, None),  # 3: stop
    (-12.741, 0.35, (1.639, 23.3)),
    (4.175, 0.731, None),  # 5
    (5.98, 0.35, (1.614, 26)),
    (3.462, 0.05, None),
    (3.894, 0.597, (1.66, 20.4)),
    (14.301, 2.449, None),
    (-30.646, 0.353, (1.544, 56)),  # 10
    (12.556, 0.41, None),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.04378, 1.862e-04, -4.2563e-04, 2.8222e-04, -7.3458e-05, 7.0575e-06, 0.0, 0.0),
    2: (19.154, -4.5821e-02, 5.5819e-02, -2.7034e-02, 6.3001e-03, -5.6754e-04, 0.0, 0.0),
    4: (37.439, -5.0241e-02, 5.9235e-02, -2.6277e-02, 5.7979e-03, -5.1388e-04, 0.0, 0.0),
    5: (-18.439, 2.2395e-02, -1.1786e-02, 1.3927e-02, -3.5195e-03, 1.9193e-04, 0.0, 0.0),
    6: (-33.519, 6.31e-02, -1.4043e-01, 1.2697e-01, -5.4203e-02, 1.1726e-02, -1.0442e-03, 0.0),
    7: (-12.091, 2.4386e-01, -3.4221e-01, 2.2569e-01, -7.4941e-02, 1.1702e-02, -6.7903e-04, 0.0),
    8: (3.6365, 1.2969e-01, -1.576e-01, 7.5901e-02, -1.4584e-02, 1.7694e-04, 1.0933e-04, 0.0),
    9: (69.593, -1.336e-02, 7.5844e-03, 1.9334e-02, -2.8578e-02, 1.7221e-02, -4.6538e-03, 4.7496e-04),
    10: (-55.172, -1.1708e-01, 3.9312e-02, -2.2597e-02, 1.0483e-02, -3.1906e-03, 5.9791e-04, -4.7577e-05),
    11: (-82.919, -1.0385e-01, 4.0736e-02, -1.9638e-02, 7.3054e-03, -1.7224e-03, 2.28e-04, -1.2212e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10288845B2/embodiment-5")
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
