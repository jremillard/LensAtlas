"""US10365460B2/embodiment-1: miniature camera lens, 7 elements, 3.65 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.65 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.454, None),  # 1: stop
    (1.987, 0.599, (1.545, 56)),
    (3.601, 0.05, None),
    (2.537, 0.21, (1.66, 20.4)),
    (2.806, 0.415, None),  # 5
    (-43.478, 0.21, (1.66, 20.4)),
    (6.42, 0.02, None),
    (INF, 0.02, None),
    (4.137, 0.591, (1.544, 55.9)),
    (32.146, 0.339, None),  # 10
    (9.897, 0.324, (1.566, 37.4)),
    (-2.204, 0.06, None),
    (-103.937, 0.374, (1.66, 20.4)),
    (7.109, 0.734, None),
    (2.46, 0.36, (1.566, 37.4)),  # 15
    (1.061, 0.5, None),
    (INF, 0.14, (1.517, 64.2)),
    (INF, 0.038, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12123, -6.0847e-03, 4.6187e-03, 1.3332e-02, -3.0928e-02, 2.3951e-02, -6.8343e-03, 1.0571e-04),
    3: (-81.463, -1.1534e-01, 2.0543e-01, -1.8722e-01, 9.3754e-02, -1.7944e-02, -4.7086e-03, 1.8878e-03),
    4: (-29.606, -1.5342e-01, 2.5024e-01, -2.0425e-01, 8.9312e-02, -1.0768e-02, -8.3259e-03, 3.2717e-03),
    5: (-21.118, -3.8433e-03, -2.1262e-02, 1.3221e-01, -1.9097e-01, 1.0349e-01, -1.5615e-02, -4.197e-03),
    6: (-60.311, -8.5367e-02, -3.3252e-02, 4.2346e-02, -6.8905e-02, 2.3887e-02, 2.2434e-03, 0.0),
    7: (-45.124, -1.4287e-01, 1.6961e-01, -1.7831e-01, 8.1342e-02, -1.0124e-02, 0.0, 0.0),
    9: (-76.236, -4.7385e-02, 8.9384e-02, -8.2708e-02, 3.3379e-02, -4.2789e-03, 0.0, 0.0),
    10: (-51.486, -1.1216e-01, 9.7452e-02, -1.1421e-01, 8.0023e-02, -3.2122e-02, 5.7028e-03, 0.0),
    11: (-24.133, -1.8206e-01, 1.6139e-01, -8.4901e-02, 2.4896e-02, -3.9237e-03, 2.6923e-04, 0.0),
    12: (-0.93591, -1.5561e-02, 2.2722e-02, 7.6147e-03, -5.2593e-03, 8.8602e-04, -4.5508e-05, -7.5216e-07),
    13: (-3.8831, 1.5908e-01, -1.61e-01, 7.3714e-02, -2.0051e-02, 2.9614e-03, -1.7671e-04, 0.0),
    14: (6.3993, 9.9712e-02, -1.1966e-01, 5.5794e-02, -1.5855e-02, 2.6818e-03, -2.4062e-04, 8.6462e-06),
    15: (-25.446, -2.2716e-01, 1.2811e-01, -5.8666e-02, 1.718e-02, -2.7854e-03, 2.3067e-04, -7.6706e-06),
    16: (-5.7271, -1.0536e-01, 5.441e-02, -1.9631e-02, 4.1573e-03, -5.0056e-04, 3.1903e-05, -8.3637e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10365460B2/embodiment-1")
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
