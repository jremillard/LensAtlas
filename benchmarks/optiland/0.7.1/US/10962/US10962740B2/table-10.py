"""US10962740B2/table-10: miniature camera lens, 7 elements, 3.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4602, None),  # 1: stop
    (1.8757, 0.6849, (1.55, 56.1)),
    (3.7292, 0.0615, None),
    (2.6342, 0.25, (1.76, 27.6)),
    (2.5428, 0.3279, None),  # 5
    (10.2124, 0.4948, (1.55, 56.1)),
    (-12.283, 0.2285, None),
    (-1.804, 0.25, (1.76, 27.6)),
    (-2.7661, 0.03, None),
    (3.0756, 0.4149, (1.73, 45.7)),  # 10
    (3.8672, 0.2769, None),
    (11.6969, 0.4988, (1.55, 48.6)),
    (-1.8989, 0.3977, None),
    (803.3138, 0.36, (1.54, 55.8)),
    (1.2718, 0.6187, None),  # 15
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.0635, None),
    (INF, -0.018519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.739, -1.6653e-02, 1.2344e-02, -4.7591e-02, 6.4487e-02, -5.727e-02, 2.6488e-02, -5.7287e-03, 0.0),
    3: (-9.3304, -1.2924e-01, 1.0399e-01, -4.1256e-02, -1.2338e-03, 1.4129e-03, 1.9494e-03, -7.7376e-04, 0.0),
    4: (-29.5452, 2.6799e-02, -2.457e-01, 5.096e-01, -5.502e-01, 3.5117e-01, -1.226e-01, 1.8523e-02, 0.0),
    5: (2.6209, -7.7138e-02, -3.5169e-02, 1.6586e-01, -2.4627e-01, 2.2937e-01, -1.2339e-01, 3.1176e-02, 0.0),
    6: (67.29, -4.3478e-02, 4.5043e-02, -2.5802e-01, 5.1734e-01, -6.0079e-01, 3.6626e-01, -9.3349e-02, 0.0),
    7: (-99.0, -7.5547e-02, 1.6037e-03, -9.6445e-02, 7.4503e-02, -3.4274e-02, 2.4583e-02, -9.9282e-03, 0.0),
    8: (1.0614, 1.2567e-01, -3.0919e-01, 5.9651e-01, -9.1202e-01, 9.1014e-01, -4.7544e-01, 1.0328e-01, 0.0),
    9: (1.9537, 2.2825e-02, -3.3515e-02, 8.0118e-02, -1.3279e-01, 1.2532e-01, -5.8466e-02, 1.0998e-02, 0.0),
    10: (1.7873, -1.8247e-01, 1.7948e-01, -1.5453e-01, 9.0631e-02, -4.0382e-02, 1.1028e-02, -1.2636e-03, 0.0),
    11: (2.143, -1.1277e-01, 8.8118e-03, 2.3758e-02, -1.6076e-02, 5.6811e-04, 1.7365e-03, -3.2185e-04, 0.0),
    12: (-39.6879, 7.2195e-02, -1.9998e-02, -6.3941e-02, 7.3837e-02, -4.3582e-02, 1.2143e-02, -1.2344e-03, 0.0),
    13: (-8.4641, 7.9259e-02, 2.3852e-02, -3.3175e-02, 1.5382e-03, 3.7902e-03, -9.9115e-04, 7.4359e-05, 0.0),
    14: (-99.0, -1.7021e-01, 9.0451e-02, -4.3979e-02, 1.8448e-02, -4.8518e-03, 7.3078e-04, -5.8312e-05, 1.9187e-06),
    15: (-6.7163, -8.2052e-02, 3.3304e-02, -9.3056e-03, 1.3726e-03, -8.147e-05, -1.1356e-06, 3.0811e-07, -8.6766e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10962740B2/table-10")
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
