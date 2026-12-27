"""US9235031B2/embodiment-5: wide-angle lens, 5 elements, 2.12 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.12 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.9468, 0.31, (1.544, 56.5)),  # 1
    (3.3116, 0.44, None),
    (INF, 0.03, None),  # 3: stop
    (4.5472, 0.63, (1.533, 55.7)),
    (-2.4441, 0.06, None),  # 5
    (-5.113, 0.23, (1.632, 23)),
    (18.0308, 0.16, None),
    (-3.713, 1.14, (1.533, 56.5)),
    (-0.7653, 0.08, None),
    (1.1969, 0.39, (1.632, 23)),  # 10
    (0.6205, 0.52, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (30.0, 2.2739e-01, -9.1043e-02, 1.2528e-01, -1.1631e-01, 1.1656e-01, -1.5769e-02),
    2: (4.8101, 3.9605e-01, -5.9706e-03, -2.6657e-01, 1.3464e+00, -1.2856e-01, 1.7483e-04),
    4: (-30.0, 5.9132e-02, -4.1236e-01, 1.4284e+00, -4.3955e+00, 8.9302e-02, -2.3274e-02),
    5: (9.6075, -6.1325e-01, 1.454e-01, 1.6853e-01, -5.2011e-02, -1.9808e-01, -1.1144e-02),
    6: (30.0, -7.7511e-01, 6.6013e-02, -1.0751e-01, 8.4355e-01, 2.0813e-01, -1.1581e-02),
    7: (-30.0, -1.2481e-01, -1.4909e-02, 1.0364e-01, -1.3895e-01, 2.0055e-02, 3.3171e-02),
    8: (13.802, 1.1631e-01, 4.1827e-02, -1.7449e-01, -2.2656e-01, 6.1015e-01, -3.9226e-01),
    9: (-2.7311, -1.8964e-01, 8.2915e-02, -5.3894e-02, 1.3613e-02, 9.4759e-03, -9.4663e-03),
    10: (-0.81773, -2.7338e-01, 7.1521e-02, -1.9094e-02, 1.8713e-03, 6.2918e-05, -1.1996e-05),
    11: (-2.7328, -1.1888e-01, 3.926e-02, -1.0479e-02, 1.7172e-03, -1.4775e-04, 3.8452e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9235031B2/embodiment-5")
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
