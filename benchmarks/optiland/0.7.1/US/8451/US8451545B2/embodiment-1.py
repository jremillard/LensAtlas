"""US8451545B2/embodiment-1: miniature camera lens, 5 elements, 4.33 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.33 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.6642, 0.533, (1.544, 55.9)),  # 1
    (10.8764, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (3.1133, 0.25, (1.634, 23.8)),
    (1.75955, 0.48, None),  # 5
    (-39.8591, 0.428, (1.544, 55.9)),
    (-8.4935, 0.618, None),
    (-9.6631, 0.941, (1.544, 55.9)),
    (-0.86575, 0.221, None),
    (-1.42336, 0.28, (1.544, 55.9)),  # 10
    (1.68083, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.833767, -1.58232e-02, 3.16938e-04, 1.90293e-02, -5.0798e-02, 5.91719e-02, -5.98706e-03),
    2: (-39.0332, -5.27194e-02, 1.25386e-01, 1.88684e-02, -1.0904e-01, 1.38384e-01, -3.21924e-02),
    4: (1.21872, -2.04864e-01, 3.13222e-01, -1.52843e-01, -1.11414e-01, 1.47237e-01, -4.62316e-02),
    5: (2.03126, -1.94118e-01, 2.12571e-01, -1.99473e-01, 8.67946e-02, -7.44427e-02, 2.34564e-02),
    6: (48.6797, -8.09187e-02, 4.62327e-03, 5.20006e-02, -3.08929e-02, 2.67335e-02, -6.97206e-03),
    7: (7.54311, -8.28529e-02, 1.53407e-02, -9.65766e-03, 1.31648e-02, 1.0269e-03, -2.51979e-05),
    8: (-48.8982, -8.9734e-02, 1.16317e-02, -1.94228e-02, 1.12452e-03, 1.02765e-03, -3.01649e-04),
    9: (-3.79352, -7.31056e-02, 2.59666e-02, -1.31784e-02, 7.66627e-04, 5.36162e-04, 3.72636e-07),
    10: (-9.21378, -4.01086e-02, 3.20483e-03, 1.66134e-03, -2.30318e-04, 9.7522e-06, -7.38679e-07),
    11: (-17.1541, -3.57146e-02, 4.81697e-03, -8.15651e-04, 2.65513e-05, 6.45422e-06, -2.63112e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8451545B2/embodiment-1")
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
