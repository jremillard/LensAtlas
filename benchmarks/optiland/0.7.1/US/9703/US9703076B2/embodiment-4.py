"""US9703076B2/embodiment-4: camera lens, 5 elements, 3.091 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.091 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-364.725, 1.020897, (1.63853, 55.45)),  # 1
    (4.78823, 4.889798, None),
    (-77.8196, 7.102083, (1.607, 26.6)),
    (-10.3333, 0.688345, None),
    (INF, 0.056885, None),  # 5: stop
    (4.15623, 1.575291, (1.63853, 55.45)),
    (-7.49948, 0.05, None),
    (-7.90771, 0.4, (1.64, 23.3)),
    (3.98254, 0.05, None),
    (2.92345, 3.101981, (1.565, 58)),  # 10
    (6.40349, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 1.704596, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (18.498754, -1.96367e-03, -3.61242e-05, -2.04164e-06, -7.23936e-08, 2.86388e-08, -1.23971e-09),
    4: (6.511311, -1.42495e-03, 1.59842e-04, 1.22506e-05, -1.28787e-06, -8.37518e-08, 2.22988e-08),
    8: (-26.020225, -3.37992e-03, 6.15969e-04, -1.80095e-04, 2.80931e-05, -1.95739e-06, 3.66678e-08),
    9: (-0.37377, 5.27692e-03, -5.01365e-04, -3.80769e-05, 1.65263e-05, 9.88359e-07, -7.12683e-08),
    10: (-1.11078, -7.16793e-04, 2.41849e-04, -1.69049e-04, 3.02435e-05, -1.45392e-06, 4.52956e-08),
    11: (-10.030622, 1.18712e-02, -1.21724e-03, 3.9891e-04, -8.86795e-05, 8.81357e-06, -2.72825e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9703076B2/embodiment-4")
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
