"""US9753249B2/table-23: camera lens, 7 elements, 9.44 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.44 / 1.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.612, 0.75, (1.606, 43.7)),  # 1
    (-23.335, 0.972, None),
    (-6.64, 1.238, (1.804, 46.6)),
    (-6.486, 1.013, None),
    (INF, -0.863, None),  # 5: stop
    (8.299, 1.419, (1.804, 46.6)),
    (12.832, 2.717, None),
    (10.063, 2.17, (1.741, 52.6)),
    (-23.938, 0.1, None),
    (26.302, 2.083, (1.804, 46.6)),  # 10
    (-10.773, 0.01, (1.514, 38.8)),
    (-10.773, 3.8, (1.847, 23.8)),
    (10.636, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 3.594, None),
]

ASPHERES = {  # surface: K, A4, A6
    8: (-1.3805, -8.0081e-05, 0.0),
    9: (2.2395, 2.9676e-04, 1.8142e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753249B2/table-23")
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
