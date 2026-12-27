"""US10558015B2/embodiment-5: camera lens, 6 elements, 2.856 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.856 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (101.6590332, 6.845, (1.497, 81.61)),  # 1
    (9.323378283, 6.375, None),
    (-35.12974147, 2.095, (1.497, 81.61)),
    (7.79031713, 14.654, None),
    (14.56844242, 5.834, (1.565, 58)),  # 5
    (-7.314881266, -1.05, None),
    (INF, 2.016, None),  # 7: stop
    (6.735765976, 2.898, (1.517, 64.2)),
    (-11.96388133, 0.059, None),
    (-18.49414222, 3.004, (2.003, 19.32)),  # 10
    (7.267793195, 1.764, None),
    (10.27041163, 3.105, (1.565, 58)),
    (-58.29395728, 0.8, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, -0.002, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-21.35118, 1.601261e-04, -5.602887e-05, 1.532181e-06, -6.230794e-08),
    6: (0.6375422, 2.842179e-04, 3.788177e-06, -3.993838e-07, 2.233592e-08),
    12: (6.983461, -3.331122e-03, -2.359219e-04, 1.047502e-05, -3.208896e-06),
    13: (48.10603, -5.550626e-04, -1.001153e-04, -2.060758e-05, 1.038766e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10558015B2/embodiment-5")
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
