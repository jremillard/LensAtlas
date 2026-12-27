"""US9235032B1/embodiment-2: miniature camera lens, 6 elements, 3.94 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.94 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.132, 0.472, (1.544, 55.9)),  # 1
    (-24.565, -0.009, None),
    (INF, 0.119, None),  # 3: stop
    (6.844, 0.26, (1.632, 23.4)),
    (2.335, 0.407, None),  # 5
    (31.938, 0.721, (1.544, 55.9)),
    (-4.244, 0.58, None),
    (-2.644, 0.566, (1.544, 55.9)),
    (-1.13, 0.05, None),
    (6.695, 0.336, (1.632, 23.4)),  # 10
    (2.705, 0.459, None),
    (-65.253, 0.3, (1.544, 55.9)),
    (1.744, 0.461, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.142, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-5.7919, 7.1999e-02, -4.6943e-02, 2.9413e-02, -2.0448e-02, 2.9083e-03, -7.8312e-03, 0.0, 0.0),
    2: (-2.9493, -5.0884e-02, 1.1352e-01, -1.479e-01, 6.4535e-02, -1.0894e-02, 0.0, 0.0, 0.0),
    4: (-10.0, -1.3094e-01, 2.8985e-01, -4.66e-01, 6.9284e-01, -8.0817e-01, 5.2175e-01, -1.2137e-01, 0.0),
    5: (-15.0, 1.8731e-02, 8.08e-02, -1.2295e-01, 9.2764e-02, 2.0671e-02, -8.0317e-02, 3.6305e-02, 0.0),
    6: (3.0, -7.3844e-02, -2.5794e-02, 1.708e-02, -3.9573e-02, 1.0725e-02, 5.5914e-03, 0.0, 0.0),
    7: (-5.1861, -7.7863e-02, -5.9605e-03, -1.3629e-02, 3.0641e-03, -6.014e-04, 0.0, 0.0, 0.0),
    8: (1.6016, -2.6916e-02, -8.9804e-03, 2.7594e-02, -6.43e-03, 3.3487e-04, 0.0, 0.0, 0.0),
    9: (-0.63362, 1.5221e-01, -1.162e-01, 8.8587e-02, -2.5969e-02, 2.8794e-03, 0.0, 0.0, 0.0),
    10: (-2.5857, -4.9866e-02, 6.1994e-03, -9.1336e-04, -3.0566e-04, -4.3447e-05, 2.0781e-05, 0.0, 0.0),
    11: (-27.311, -8.3552e-03, -7.7296e-03, 1.5592e-03, -8.4475e-06, -2.4505e-05, 1.5003e-06, 0.0, 0.0),
    12: (3.0, -9.7813e-02, 6.7667e-02, -3.7741e-02, 1.3166e-02, -2.5631e-03, 2.5689e-04, -1.0501e-05, 8.5443e-09),
    13: (-6.3738, -7.6152e-02, 4.2531e-02, -1.9309e-02, 6.0091e-03, -1.2274e-03, 1.5479e-04, -1.0868e-05, 3.229e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235032B1/embodiment-2")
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
