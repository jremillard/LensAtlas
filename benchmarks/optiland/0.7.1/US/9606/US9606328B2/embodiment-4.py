"""US9606328B2/embodiment-4: miniature camera lens, 7 elements, 4.67 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.67 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.004, 0.505, (1.544, 55.9)),  # 1
    (-71.361, 0.076, None),
    (4.039, 0.333, (1.544, 55.9)),
    (18.668, 0.005, None),
    (INF, 0.045, None),  # 5: stop
    (10.076, 0.252, (1.639, 23.5)),
    (3.197, 0.385, None),
    (6.861, 0.55, (1.544, 55.9)),
    (-7.101, 0.307, None),
    (-1.984, 0.498, (1.544, 55.9)),  # 10
    (-1.831, 0.243, None),
    (-116.018, 0.758, (1.639, 23.5)),
    (5.292, 0.35, None),
    (2.834, 0.939, (1.544, 55.9)),
    (1.807, 0.64, None),  # 15
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.214, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.6565, -8.61e-03, -3.8418e-03, 8.0492e-03, -7.1515e-03, 3.0658e-03, -4.7692e-04, 0.0),
    2: (90.0, -7.2708e-02, 1.0026e-01, -8.554e-02, 4.4242e-02, -1.1987e-02, 1.3608e-03, 0.0),
    3: (-7.6309, -7.2703e-02, 1.0658e-01, -1.1657e-01, 4.6288e-02, 2.3859e-03, -4.5682e-03, 0.0),
    4: (-1.0, 1.307e-02, -1.0564e-01, 5.5535e-02, -7.2527e-02, 1.0726e-01, -4.7626e-02, 0.0),
    6: (-74.925, 1.3758e-03, -3.6431e-02, -2.332e-02, 1.6665e-02, 5.9465e-02, -4.0104e-02, 0.0),
    7: (-12.814, -9.3402e-03, -2.3807e-03, 6.2161e-03, 1.4036e-03, -4.168e-06, 0.0, 0.0),
    8: (-90.0, -5.7363e-03, -7.3057e-03, -2.4487e-03, 2.2376e-03, 1.2003e-03, 0.0, 0.0),
    9: (14.197, -5.0454e-02, 2.7742e-02, -1.7272e-02, -1.3138e-02, 1.9781e-02, -8.2637e-03, 1.1134e-03),
    10: (0.83719, 2.1556e-02, 2.4165e-02, 4.7832e-03, -2.6945e-02, 2.2513e-02, -5.0563e-03, 0.0),
    11: (-11.348, -9.1469e-02, 7.5936e-02, -5.3862e-02, 2.3442e-02, -5.2889e-03, 7.0466e-04, 0.0),
    12: (90.0, 6.2764e-02, -1.2331e-01, 1.0025e-01, -5.9173e-02, 1.8921e-02, -2.7217e-03, 0.0),
    13: (-90.0, -1.6772e-02, 4.7185e-03, -4.8129e-03, 1.2078e-03, -1.1401e-04, 3.3298e-06, 0.0),
    14: (-2.1324, -1.9344e-01, 8.4367e-02, -3.0448e-02, 7.9586e-03, -1.2523e-03, 1.0511e-04, -3.6505e-06),
    15: (-2.8934, -9.9396e-02, 4.0125e-02, -1.1453e-02, 2.0242e-03, -2.1108e-04, 1.1914e-05, -2.817e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606328B2/embodiment-4")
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
