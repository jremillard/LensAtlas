"""US11137577B2/embodiment-9: camera lens, 6 elements, 10.5 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.5 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.045, None),  # 1: stop
    (2.894, 2.462, (1.545, 56.1)),
    (-142.611, 0.362, None),
    (-5.561, 0.25, (1.614, 26)),
    (3.118, 0.051, None),  # 5
    (2.214, 0.721, (1.544, 56)),
    (12.32, 0.614, None),
    (-7.857, 0.25, (1.614, 26)),
    (4.437, 0.068, None),
    (5.916, 0.659, (1.669, 19.4)),  # 10
    (-4.429, 0.4, None),
    (-21.022, 0.403, (1.834, 37.3)),
    (8.359, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.763, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.025609, -1.9041e-03, 3.5105e-04, -2.3884e-04, 4.4479e-05, -3.8478e-06, -4.4269e-07, 6.866e-08),
    3: (-99.0, 1.016e-02, -1.8004e-03, -8.2873e-03, 5.5961e-03, -1.5254e-03, 1.8809e-04, -7.6333e-06),
    4: (-22.347, 1.4179e-01, -1.5035e-01, 6.9391e-02, -1.4283e-02, 5.452e-04, 1.9885e-04, -1.5358e-05),
    5: (2.9525, 1.2212e-01, -7.8304e-02, 3.3026e-02, -8.985e-02, 9.3118e-02, -3.7877e-02, 5.3735e-03),
    6: (0.97712, -3.6942e-02, 4.4526e-02, 4.6953e-02, -1.6844e-01, 1.4043e-01, -4.9322e-02, 6.315e-03),
    7: (25.109, 9.9143e-03, -2.6905e-02, 7.8462e-02, -1.0551e-01, 6.5783e-02, -1.9678e-02, 2.2517e-03),
    8: (28.224, -1.6974e-02, 1.4903e-01, -3.4066e-01, 3.3271e-01, -2.008e-01, 6.947e-02, -1.0241e-02),
    9: (-99.0, -2.6126e-02, 2.4149e-01, -4.0385e-01, 2.7108e-01, -9.582e-02, 1.8202e-02, -1.5295e-03),
    10: (-11.753, -8.8913e-02, 2.6329e-01, -3.1902e-01, 2.0546e-01, -7.1642e-02, 1.2566e-02, -8.3746e-04),
    11: (-33.524, -5.7089e-02, 6.5444e-02, -8.4493e-02, 8.2741e-02, -3.8941e-02, 8.1042e-03, -5.7249e-04),
    12: (10.761, -1.2679e-01, 3.146e-02, -4.7101e-03, -4.0793e-04, 3.2177e-05, 0.0, 0.0),
    13: (-99.0, -9.7464e-02, 3.8016e-02, -1.2039e-02, 2.3127e-03, -1.8467e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11137577B2/embodiment-9")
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
