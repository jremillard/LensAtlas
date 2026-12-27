"""US9798111B2/embodiment-5: miniature camera lens, 5 elements, 4.209 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.209 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.54109, None),  # 1: stop
    (1.94778, 0.646688, (1.565, 58)),
    (6.03771, 0.808171, None),
    (-4.39423, 0.296636, (1.65, 21.4)),
    (-5.53463, 0.108087, None),  # 5
    (-7.53982, 0.2, (1.65, 21.4)),
    (-6.13186, 0.093294, None),
    (-3.80138, 1.17407, (1.565, 58)),
    (-1.1079, 0.05, None),
    (8.14431, 0.630687, (1.583, 30.2)),  # 10
    (1.14728, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.952368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.747515, 2.47064e-02, 2.63578e-02, -2.14518e-02, 5.29933e-03, 4.40566e-03, -1.95481e-03),
    3: (12.497346, -9.23431e-05, -5.1614e-03, 2.86506e-03, -3.33368e-03, 2.80284e-03, -1.36893e-03),
    4: (6.846206, -6.55236e-02, 5.68629e-03, 1.01153e-02, 1.54374e-03, -8.84763e-03, 3.05936e-03),
    5: (10.112645, -5.10135e-02, -4.25165e-04, 2.02521e-02, -2.58657e-03, -6.95606e-03, 1.23844e-03),
    6: (32.701259, -2.71571e-02, -1.7275e-02, -7.56357e-03, 4.58729e-03, 6.12851e-03, -4.10701e-03),
    7: (14.397738, -6.43261e-03, -1.19084e-02, 3.83696e-04, 4.87453e-04, 2.34424e-03, -4.3217e-04),
    8: (-4.35146, 6.85033e-03, 8.64035e-03, -1.2047e-03, -4.42725e-05, 1.36688e-05, -9.47643e-06),
    9: (-4.039633, -3.44124e-02, 7.21975e-03, 7.67209e-04, 1.0428e-04, -4.74733e-05, -3.16518e-06),
    10: (-36.35709, -4.64977e-02, 4.81182e-03, -1.08376e-04, 6.29657e-06, 1.11587e-05, -1.96697e-06),
    11: (-6.835411, -3.17529e-02, 5.00275e-03, -5.51816e-04, -1.70537e-05, 8.26503e-06, -4.8446e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798111B2/embodiment-5")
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
