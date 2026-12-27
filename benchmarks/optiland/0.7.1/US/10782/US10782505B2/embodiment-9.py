"""US10782505B2/embodiment-9: miniature camera lens, 6 elements, 8.12 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.12 / 1.67

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.287, None),  # 1: stop
    (2.76, 1.636, (1.545, 56)),
    (22.008, 0.073, None),
    (8.208, 0.75, (1.545, 56)),
    (-44.393, 0.134, None),  # 5
    (70.828, 0.23, (1.688, 18.7)),
    (4.531, 0.748, None),
    (-5.518, 0.37, (1.544, 56)),
    (-5.883, 0.344, None),
    (-5.651, 1.446, (1.688, 18.7)),  # 10
    (-4.702, 0.448, None),
    (143.447, 0.787, (1.544, 56)),
    (4.52, 0.386, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 1.093, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32545, 5.5528e-04, 1.9511e-04, 1.1289e-05, -2.2263e-05, 6.195e-06, -6.0889e-07, 0.0),
    3: (17.947, 6.2277e-03, -4.5016e-03, 4.5683e-04, 2.4827e-04, -7.2065e-05, 5.867e-06, 0.0),
    4: (-3.1282, 8.7688e-03, -5.4233e-03, -1.2898e-03, 1.1226e-03, -2.3554e-04, 1.7714e-05, 0.0),
    5: (-3.7429, 8.2088e-03, -9.6198e-03, 3.4939e-03, -5.9667e-04, 3.3219e-05, 1.9009e-06, 0.0),
    6: (-61.72, -6.7152e-03, 1.5158e-02, -4.8814e-03, 7.4927e-04, -5.9472e-05, 1.3205e-06, 0.0),
    7: (-30.457, 2.8981e-02, 2.8445e-03, 4.9034e-03, -2.9957e-03, 7.3101e-04, 0.0, 0.0),
    8: (2.6604, -1.0569e-02, 1.9728e-02, -6.1329e-03, 3.7425e-04, 3.9614e-04, -5.3833e-05, 0.0),
    9: (9.996, -1.5158e-03, 2.1582e-02, -1.2856e-02, 3.7666e-03, -6.5471e-04, 6.916e-05, 0.0),
    10: (8.7261, -6.6504e-03, 6.2336e-03, -9.0677e-03, 3.9137e-03, -1.2324e-03, 1.5987e-04, 0.0),
    11: (-2.2827, -1.9464e-02, 1.149e-02, -6.697e-03, 2.2048e-03, -4.8028e-04, 6.2245e-05, -3.478e-06),
    12: (-8.0953, -8.1132e-02, 3.4348e-02, -1.3971e-02, 4.082e-03, -8.3603e-04, 1.0273e-04, -5.5572e-06),
    13: (-26.636, -3.7519e-02, 9.728e-03, -2.5868e-03, 4.704e-04, -5.6368e-05, 3.9569e-06, -1.2328e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-9")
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
