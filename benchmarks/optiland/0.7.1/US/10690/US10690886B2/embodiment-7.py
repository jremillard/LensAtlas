"""US10690886B2/embodiment-7: miniature camera lens, 7 elements, 3.93 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.408, None),  # 1: stop
    (1.779, 0.624, (1.545, 56)),
    (32.824, 0.03, None),
    (5.957, 0.23, (1.615, 24.4)),
    (2.915, 0.214, None),  # 5
    (31.062, 0.25, (1.66, 20.3)),
    (9.128, 0.16, None),
    (6.924, 0.489, (1.544, 55.9)),
    (106.536, 0.098, None),
    (1306.401, 0.3, (1.66, 20.3)),  # 10
    (6.454, 0.187, None),
    (12.253, 0.609, (1.553, 48)),
    (-1.292, 0.308, None),
    (-4.537, 0.379, (1.517, 56)),
    (1.379, 0.4, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.492, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.26229, -1.2609e-02, 2.2305e-02, -6.4315e-02, 7.9848e-02, -5.1773e-02, 1.2874e-02, 0.0),
    3: (81.123, -7.3075e-02, 1.3663e-01, -1.1339e-01, 3.805e-02, 2.1952e-04, 0.0, 0.0),
    4: (12.442, -1.2224e-01, 1.2329e-01, 9.7475e-03, -1.8032e-01, 1.7624e-01, -5.5925e-02, 0.0),
    5: (-10.294, -1.8418e-02, -5.5858e-02, 9.3473e-02, -1.6546e-01, 8.3699e-02, -1.0052e-02, 0.0),
    6: (-99.0, -5.8469e-02, -4.9344e-02, 2.3847e-02, -4.6592e-02, 3.1748e-02, 0.0, 0.0),
    7: (-6.6852, -7.2883e-02, 1.3097e-02, -3.4711e-02, 6.576e-02, -1.8386e-02, 0.0, 0.0),
    8: (31.707, -8.291e-02, -4.575e-02, 1.1651e-02, -1.4375e-02, 1.3364e-02, -7.2932e-03, 0.0),
    9: (-99.0, -9.0886e-03, -5.2905e-01, 1.1773e+00, -1.6196e+00, 1.303e+00, -5.6e-01, 9.784e-02),
    10: (90.0, -1.2564e-01, -4.3334e-01, 9.9843e-01, -1.0225e+00, 5.3312e-01, -1.1634e-01, 0.0),
    11: (-11.022, -1.4525e-01, -1.959e-01, 3.9645e-01, -2.856e-01, 9.2536e-02, -1.0542e-02, 0.0),
    12: (58.876, -7.6552e-03, -5.9715e-02, -1.7537e-01, 3.2402e-01, -2.3458e-01, 7.9753e-02, -1.0341e-02),
    13: (-7.1833, -1.1451e-01, 2.2912e-01, -3.3446e-01, 2.4909e-01, -9.3995e-02, 1.7581e-02, -1.3093e-03),
    14: (-8.6761, -1.2124e-01, -1.8359e-02, 5.2933e-02, -2.1264e-02, 3.9252e-03, -3.5559e-04, 1.2752e-05),
    15: (-7.6176, -1.0995e-01, 5.5603e-02, -1.9546e-02, 4.4756e-03, -6.5033e-04, 5.3472e-05, -1.8363e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690886B2/embodiment-7")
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
