"""US9366845B2/embodiment-11: miniature camera lens, 7 elements, 3.97 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.97 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.689, 0.48, (1.572, 56)),  # 1
    (-11.221, 0.1, None),
    (20.389, 0.24, (1.614, 25.6)),
    (5.993, 0.067, None),
    (INF, 0.035, None),  # 5: stop
    (2.31, 0.308, (1.535, 55.7)),
    (2.656, 0.341, None),
    (4.637, 0.543, (1.535, 55.7)),
    (-7.207, 0.251, None),
    (-1.862, 0.265, (1.634, 23.8)),  # 10
    (-4.085, 0.249, None),
    (2.265, 0.889, (1.535, 55.7)),
    (4.247, 0.352, None),
    (2.131, 0.763, (1.535, 55.7)),
    (1.408, 0.55, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-14.769, -9.8407e-03, 1.5354e-03, 9.7206e-03, -7.4572e-03, 2.5872e-03, -5.016e-04, 0.0),
    2: (-45.979, -5.9328e-02, 1.0257e-01, -8.6269e-02, 4.2217e-02, -1.2253e-02, 1.5058e-03, 0.0),
    3: (62.402, -7.3776e-02, 1.0799e-01, -1.2667e-01, 5.0677e-02, 7.1679e-03, -6.4004e-03, 0.0),
    4: (-54.0, -6.8889e-03, -8.7287e-02, 9.4593e-02, -9.9074e-02, 7.0383e-02, -1.7445e-02, 0.0),
    6: (-7.3837, 2.2836e-03, -4.0189e-02, -4.3427e-02, -2.0134e-04, 5.9565e-02, -4.6875e-02, 0.0),
    7: (-9.204, -2.9656e-02, -3.8413e-02, -1.8369e-02, -1.2093e-02, -6.8416e-07, 0.0, 0.0),
    8: (-44.51, 2.6417e-03, -1.5849e-02, -6.8958e-03, -1.3932e-03, -5.5272e-03, 0.0, 0.0),
    9: (28.925, -5.5882e-02, 2.9817e-02, -2.1791e-02, -1.5702e-02, 1.9813e-02, -6.6508e-03, 1.1131e-03),
    10: (0.72093, -7.1097e-03, 6.5856e-02, -7.587e-02, 4.5555e-02, -9.1657e-03, 2.1721e-03, 0.0),
    11: (0.65032, -8.2312e-02, 8.4288e-02, -5.2882e-02, 2.3573e-02, -5.2664e-03, 6.6547e-04, 0.0),
    12: (-9.5414, -1.528e-02, 1.016e-02, -1.335e-02, 5.0657e-03, -1.3056e-03, 1.4568e-04, 0.0),
    13: (-59.601, 4.474e-03, 2.4525e-03, -4.8344e-03, 1.2126e-03, -1.1296e-04, 3.5073e-06, 0.0),
    14: (-3.2824, -1.8301e-01, 5.5965e-02, -1.0343e-02, 1.4678e-03, -1.5047e-04, 9.3125e-06, -2.5895e-07),
    15: (-1.9943, -1.2462e-01, 4.7412e-02, -1.3383e-02, 2.472e-03, -2.7621e-04, 1.6753e-05, -4.2022e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9366845B2/embodiment-11")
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
