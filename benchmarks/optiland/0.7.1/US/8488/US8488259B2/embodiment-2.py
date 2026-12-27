"""US8488259B2/embodiment-2: miniature camera lens, 5 elements, 4.85 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.85 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.59505, 0.689, (1.544, 55.9)),  # 1
    (-44.8755, -0.003, None),
    (INF, 0.105, None),  # 3: stop
    (-25.0, 0.326, (1.632, 23.4)),
    (4.2672, 0.21, None),  # 5
    (INF, 0.422, None),
    (-2.86636, 0.422, (1.632, 23.4)),
    (-4.103, -0.272, None),
    (INF, 0.487, None),
    (-2.77192, 0.843, (1.544, 55.9)),  # 10
    (-0.86472, -0.687, None),
    (INF, 0.915, None),
    (-2.80028, 0.4, (1.53, 55.8)),
    (1.73165, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.749, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.59868, 1.88908e-01, -1.39518e-01, 1.01088e-01, -6.07834e-02, 1.66607e-02, -8.14078e-03),
    2: (1.0, -2.079e-02, 4.0645e-02, -1.27051e-01, 1.45159e-01, -9.52121e-02, 2.35735e-02),
    4: (-14.7513, 3.59197e-02, -1.36732e-03, 1.21793e-01, -3.16396e-01, 3.80129e-01, -1.57284e-01),
    5: (0.00000000000000139767, 5.8911e-02, 1.41823e-02, 5.73711e-02, -9.41661e-02, 1.37616e-01, -3.68184e-02),
    7: (-14.5788, -2.1572e-01, -1.00347e-01, 1.7136e-01, -1.85988e-01, 1.06062e-01, 0.0),
    8: (1.0, -8.11479e-02, -6.52166e-02, 7.20277e-02, -1.72256e-02, 3.896e-03, 0.0),
    10: (2.38885, -4.95464e-03, 6.92739e-02, -9.51186e-02, 9.98295e-02, -4.93576e-02, 8.98388e-03),
    11: (-3.32033, -9.65746e-02, 9.03937e-02, -5.77547e-02, 2.37241e-02, -4.47898e-03, -1.19601e-05),
    13: (-36.1059, -1.94296e-02, -1.96532e-02, 7.3492e-03, -4.43711e-04, -1.71125e-04, -2.2336e-06),
    14: (-14.846, -5.28875e-02, 1.1489e-02, -3.09288e-03, 5.9648e-04, -7.12886e-05, 2.83766e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-2")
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
