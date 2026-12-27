"""US9244255B2/table-1: camera lens, 5 elements, 3.64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.64 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.5, 1.85, (1.54, 56)),  # 1
    (3.3, 3.48, None),
    (29.9, 5.19, (1.62, 26)),
    (46.9, 0.41, None),
    (INF, 1.01, None),  # 5: stop
    (22.6, 3.79, (1.54, 56)),
    (-3.3, 0.09, None),
    (13.0, 4.18, (1.6, 68)),
    (-5.9, 0.0, None),
    (-5.9, 2.01, (1.92, 19)),  # 10
    (38.4, 2.0, None),
    (INF, 0.6, None),
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A2, A3, A4, A5
    1: (-1.0, 1.74e-04, -1e-05, 0.0, 0.0),
    2: (-1.854613, -2.5e-04, -8e-06, -4e-06, 0.0),
    3: (-399.095496, 4.8e-05, -9.8e-05, 6e-06, 0.0),
    4: (-1.0, 2.952e-03, 1.623e-03, -7.28e-04, 1.5e-04),
    6: (-1.0, -1.401e-03, 4.47e-04, 4e-06, -3e-06),
    7: (-1.927943, 3.3e-05, -2.02e-04, 4.1e-05, -4e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244255B2/table-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
