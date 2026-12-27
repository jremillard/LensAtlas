"""US11249282B2/embodiment-11: miniature camera lens, 7 elements, 4.33 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.477, None),  # 1: stop
    (1.859, 0.722, (1.543, 56.5)),
    (8.756, 0.054, None),
    (4.312, 0.18, (1.688, 18.7)),
    (2.797, 0.262, None),  # 5
    (INF, 0.119, None),
    (-119.645, 0.451, (1.543, 56.5)),
    (220.273, 0.067, None),
    (4.123, 0.308, (1.656, 21.3)),
    (4.213, 0.378, None),  # 10
    (53.924, 0.398, (1.559, 40.4)),
    (3.232, 0.105, None),
    (2.032, 0.563, (1.544, 56)),
    (-2.24, 0.345, None),
    (-8.8, 0.345, (1.534, 55.9)),  # 15
    (1.472, 0.5, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.406, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.12971, 1.4442e-03, 1.2859e-02, -3.1681e-02, 4.6871e-02, -3.9652e-02, 1.7578e-02, -3.5432e-03, 0.0),
    3: (31.862, -6.843e-02, 9.9055e-02, -8.5562e-02, 2.5816e-02, 3.8514e-03, -3.4688e-03, 0.0, 0.0),
    4: (0.36814, -1.1607e-01, 1.3509e-01, -7.3047e-02, -1.2215e-02, 3.7894e-02, -1.1469e-02, 0.0, 0.0),
    5: (-1.0015, -6.3337e-02, 5.7425e-02, -1.7368e-02, -1.6129e-02, 1.7501e-02, 0.0, 0.0, 0.0),
    7: (90.0, -7.0126e-03, -6.2053e-02, 9.1743e-02, -1.47e-01, 1.0088e-01, -2.4329e-02, 0.0, 0.0),
    8: (-90.0, -1.6292e-01, 1.6107e-01, -8.8892e-02, -7.2829e-02, 9.0963e-02, -2.6588e-02, 0.0, 0.0),
    9: (-53.541, -1.6134e-01, 2.8331e-02, 7.3287e-02, -1.4035e-01, 7.3511e-02, -1.2368e-02, 0.0, 0.0),
    10: (-22.26, -8.1399e-02, -3.6784e-02, 1.1076e-01, -1.3767e-01, 9.0065e-02, -3.3003e-02, 5.5551e-03, 0.0),
    11: (90.0, -1.1806e-01, 1.9367e-01, -2.3814e-01, 1.7856e-01, -7.8754e-02, 1.8339e-02, -1.7106e-03, -1.6242e-06),
    12: (-15.561, -3.3676e-01, 2.9762e-01, -2.3854e-01, 1.3287e-01, -4.184e-02, 6.7983e-03, -4.4828e-04, 0.0),
    13: (-8.1188, -5.9165e-02, 6.2497e-02, -7.1756e-02, 2.8516e-02, -5.5752e-03, 6.8687e-04, -4.8389e-05, 0.0),
    14: (-12.224, 1.2741e-01, -4.1458e-02, -2.8894e-02, 2.0881e-02, -4.9325e-03, 4.4796e-04, 2.1419e-07, 0.0),
    15: (3.4827, -1.5615e-01, 1.7177e-02, 3.4438e-02, -1.6709e-02, 3.5568e-03, -4.0652e-04, 2.4333e-05, -5.9936e-07),
    16: (-7.2683, -1.303e-01, 6.7915e-02, -2.5475e-02, 6.863e-03, -1.2831e-03, 1.523e-04, -1.0072e-05, 2.8015e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249282B2/embodiment-11")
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
