"""US10302908B2/embodiment-5: miniature camera lens, 6 elements, 2.555 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.555 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.08445, 0.878363, (1.59349, 67)),  # 1
    (5.38456, 1.762624, None),
    (14.13393, 0.735907, (1.565, 58)),
    (2.3699, 1.50861, None),
    (5.18797, 4.008553, (1.65, 21.4)),  # 5
    (9.66187, 0.430316, None),
    (INF, 0.578034, None),  # 7: stop
    (-18.8149, 1.319616, (1.565, 58)),
    (-3.38679, 0.094508, None),
    (5.95244, 3.353675, (1.565, 58)),  # 10
    (-3.57578, 0.081438, None),
    (-3.29245, 1.183025, (1.65, 21.4)),
    (-7.86314, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 2.715328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (3.664034, 7.15778e-04, -2.89941e-06, -1.43016e-07, -3.19507e-08),
    4: (-0.592161, -3.36189e-03, 7.55903e-05, 2.90932e-05, -1.21715e-06),
    5: (-3.616903, 1.31594e-04, 3.55809e-05, 1.51621e-06, 9.25671e-09),
    6: (19.93441, 5.413e-03, 3.46193e-04, 3.778e-04, 1.55075e-05),
    8: (39.762995, 2.47499e-03, -1.67374e-04, -1.34995e-04, 2.35573e-05),
    9: (0.625535, -8.178e-04, -2.83858e-04, -1.63484e-05, -9.95587e-06),
    10: (-1.320795, -9.75766e-04, -5.24725e-05, 1.04915e-06, -2.40475e-06),
    11: (-0.018458, -1.27375e-03, 1.73659e-04, 7.04051e-06, 1.15367e-06),
    12: (-0.137758, 3.64019e-04, -9.76519e-06, 2.23648e-05, 2.32023e-06),
    13: (-13.760266, 1.67432e-03, 8.41341e-07, -9.75738e-06, 2.30307e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302908B2/embodiment-5")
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
