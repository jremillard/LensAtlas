"""US11106014B2/embodiment-3: miniature camera lens, 9 elements, 5.24 mm, f/1.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.24 / 1.62

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.606, None),  # 1: stop
    (2.189, 0.755, (1.532, 57.1)),
    (7.26, 0.035, None),
    (2.547, 0.24, (1.6, 27)),
    (1.68, 0.113, None),  # 5
    (2.801, 0.617, (1.532, 57.1)),
    (-18.383, 0.03, None),
    (-28.935, 0.15, (1.6, 27)),
    (8.088, 0.141, None),
    (INF, 0.221, None),  # 10
    (-14.663, 0.152, (1.642, 22.5)),
    (-16.753, 0.05, None),
    (-16.172, 0.37, (1.639, 23.5)),
    (38.207, 0.246, None),
    (8.056, 0.383, (1.582, 30.2)),  # 15
    (20.504, 0.179, None),
    (4.712, 0.534, (1.6, 27)),
    (6.353, 0.316, None),
    (5.508, 0.536, (1.532, 57.1)),
    (2.143, 0.5, None),  # 20
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0023814, -2.5295e-03, 1.1854e-03, -4.8937e-03, 3.3144e-03, -1.3256e-03, 1.6742e-04, 0.0, 0.0),
    3: (4.7485, -1.3643e-02, 8.9009e-04, 8.8627e-03, -1.0141e-02, 3.9811e-03, -5.2637e-04, 0.0, 0.0),
    4: (0.14094, -8.3258e-02, 5.6947e-03, 3.6469e-02, -3.5605e-02, 1.3903e-02, -1.9251e-03, 0.0, 0.0),
    5: (-0.21718, -9.0802e-02, -1.3705e-02, 3.2111e-02, -2.7622e-02, 1.2911e-02, -2.4126e-03, 0.0, 0.0),
    6: (0.76335, -7.3171e-03, -6.7085e-03, -2.1165e-02, 2.8645e-02, -9.49e-03, 9.0183e-04, 0.0, 0.0),
    7: (74.025, -3.1555e-03, 2.2529e-02, -7.496e-02, 9.8081e-02, -5.464e-02, 1.13e-02, 0.0, 0.0),
    8: (18.574, 7.7652e-03, 1.6731e-02, -8.2201e-02, 1.0778e-01, -6.2246e-02, 1.3951e-02, 0.0, 0.0),
    9: (21.404, 2.857e-03, -1.1345e-02, -9.9437e-03, 1.6153e-02, -6.9295e-03, 1.6913e-03, 0.0, 0.0),
    11: (18.341, -5.4315e-02, 3.1291e-02, -2.3112e-01, 3.0368e-01, -1.5173e-01, 2.5682e-02, 0.0, 0.0),
    12: (99.0, -3.9261e-02, 2.7427e-01, -6.3117e-01, 6.0459e-01, -2.6047e-01, 4.2177e-02, 0.0, 0.0),
    13: (-23.739, -7.3045e-02, 3.4538e-01, -5.8209e-01, 4.927e-01, -2.3056e-01, 5.858e-02, -6.5571e-03, 0.0),
    14: (0.0, -9.7676e-02, 8.0042e-02, -8.646e-02, 7.5273e-02, -4.7996e-02, 1.7262e-02, -2.4437e-03, 0.0),
    15: (-44.227, -2.0363e-02, -2.5596e-02, -1.4572e-02, 2.8256e-02, -1.9088e-02, 5.5715e-03, -5.733e-04, 0.0),
    16: (-8.3205, 1.2537e-02, -1.0896e-01, 9.056e-02, -4.6995e-02, 1.4487e-02, -2.2626e-03, 1.3485e-04, 0.0),
    17: (-7.8008, 1.3091e-02, -1.2204e-01, 9.2648e-02, -4.047e-02, 8.3465e-03, -1.7412e-04, -1.7214e-04, 1.6753e-05),
    18: (0.76647, 1.967e-03, -7.167e-02, 5.3546e-02, -2.2849e-02, 5.8198e-03, -8.5746e-04, 6.7061e-05, -2.1463e-06),
    19: (0.40859, -1.8136e-01, 3.65e-02, 7.902e-03, -5.08e-03, 1.0654e-03, -1.1706e-04, 6.7688e-06, -1.6291e-07),
    20: (-1.0, -1.8271e-01, 7.4817e-02, -2.4558e-02, 5.8107e-03, -9.0056e-04, 8.4749e-05, -4.3656e-06, 9.4349e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11106014B2/embodiment-3")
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
