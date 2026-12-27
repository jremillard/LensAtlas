"""US11106014B2/embodiment-7: miniature camera lens, 8 elements, 3.63 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.63 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.5, (1.699, 30.1)),  # 1
    (172.298, 0.15, None),
    (2.458, 0.367, (1.544, 56)),
    (5.712, 0.116, None),
    (INF, 0.188, None),  # 5: stop
    (-12.329, 0.48, (1.544, 56)),
    (-2.503, -0.23, None),
    (INF, 0.25, None),
    (INF, 0.18, (1.584, 28.2)),
    (INF, 0.058, None),  # 10
    (-107.296, 0.18, (1.614, 26)),
    (3.376, 0.255, None),
    (11.3, 0.532, (1.562, 44.6)),
    (6.272, 0.2, None),
    (-6.744, 1.149, (1.544, 56)),  # 15
    (-1.073, 0.02, None),
    (-2.382, 0.38, (1.614, 26)),
    (-4.88, 0.02, None),
    (1.203, 0.572, (1.544, 56)),
    (0.751, 1.0, None),  # 20
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-1.5169, 1.4317e-02, -4.8592e-02, 1.203e-01, -1.8245e-01, 1.0994e-01, -2.3775e-02, 0.0, 0.0, 0.0),
    4: (0.69776, -2.4445e-02, -2.176e-02, 4.5086e-02, -1.6151e-01, 1.7441e-01, -5.867e-02, 0.0, 0.0, 0.0),
    6: (-99.0, -6.846e-02, 1.202e-01, -5.9721e-01, 1.303e+00, -1.4545e+00, 6.2114e-01, 0.0, 0.0, 0.0),
    7: (-2.5149, -8.8427e-03, -1.0881e-01, -1.6e-01, 5.4695e-01, -5.9767e-01, 2.1319e-01, 0.0, 0.0, 0.0),
    9: (0.0, -2.2314e-02, -1.4063e-01, 8.6526e-02, -1.6682e-01, 3.0815e-01, -3.2533e-01, 1.1326e-01, 0.0, 0.0),
    12: (-10.417, -3.8242e-02, 5.5993e-02, -8.7474e-02, 7.2604e-02, -3.4761e-02, 9.2241e-03, -1.0763e-03, 0.0, 0.0),
    13: (-99.0, -1.118e-01, 8.0073e-02, -1.2074e-01, 1.285e-01, -6.5999e-02, 1.6411e-02, -1.626e-03, 0.0, 0.0),
    14: (1.6826, -8.8479e-02, 2.7382e-02, -1.5447e-02, 3.3274e-02, -2.9442e-02, 9.4311e-03, -9.9749e-04, 0.0, 0.0),
    15: (2.7441, -5.6314e-02, -8.5948e-03, 6.4271e-03, 1.2315e-01, -1.5814e-01, 8.5085e-02, -2.3693e-02, 3.378e-03, -1.9597e-04),
    16: (-1.9399, -3.581e-02, 1.8882e-03, -4.2197e-03, 6.4877e-03, -2.5966e-03, 1.0659e-03, -3.8959e-04, 7.3572e-05, -5.2421e-06),
    17: (-17.662, 1.538e-01, -6.3781e-02, 1.0943e-02, 5.4766e-04, -7.3603e-04, 1.6708e-04, -1.8578e-05, 1.0452e-06, -2.3816e-08),
    18: (-99.0, 2.1338e-01, -1.2149e-01, 4.0013e-02, -8.8451e-03, 1.3149e-03, -1.2824e-04, 7.8244e-06, -2.7013e-07, 4.0255e-09),
    19: (-0.99367, -1.731e-01, 6.7972e-02, -1.965e-02, 2.8715e-03, -6.0979e-05, -4.1429e-05, 6.134e-06, -3.6743e-07, 8.4108e-09),
    20: (-2.7467, -7.483e-02, 3.6053e-02, -1.2248e-02, 2.5715e-03, -3.3847e-04, 2.7728e-05, -1.3311e-06, 3.2169e-08, -2.5628e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 11, 5: 13, 6: 15, 7: 17, 8: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-7")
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
