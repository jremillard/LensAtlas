"""US9823444B2/embodiment-4: camera lens, 5 elements, 2.024 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.024 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (41.53627, 5.0, (1.593493, 67.0018)),  # 1
    (6.00969, 6.424281, None),
    (3.68809, 0.4, (1.565, 58)),
    (1.71293, 1.068001, None),
    (3.5587, 3.393058, (1.80809, 22.76)),  # 5
    (3.81838, 0.234098, None),
    (INF, 0.05, None),  # 7: stop
    (16.57092, 2.094562, (1.565, 58)),
    (-2.13492, 0.05, None),
    (4.99277, 1.435636, (1.565, 58)),  # 10
    (17.09941, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.4344, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.186808, 2.26479e-03, -2.3915e-04, -1.51535e-04, 8.31548e-06, -4.1694e-18, -2.04711e-20),
    4: (-0.463621, 8.00299e-03, -1.04528e-03, 1.85404e-04, -1.57869e-04, -4.18204e-18, -2.04704e-20),
    8: (-50.0, -2.39805e-02, 3.00408e-04, -7.546e-03, 4.58449e-04, -4.18214e-18, -2.04703e-20),
    9: (0.225852, 3.64499e-03, -4.61449e-04, 3.43762e-04, -2.08891e-05, -4.18541e-18, -2.04707e-20),
    10: (-0.606927, -8.15824e-04, -1.10551e-04, 4.00244e-05, 5.99226e-06, -4.1952e-18, -2.05762e-20),
    11: (45.188404, -1.34149e-03, -8.20069e-04, 1.17441e-05, 1.38639e-05, -3.99641e-18, -2.03328e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823444B2/embodiment-4")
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
