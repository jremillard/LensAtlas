"""US12271053B2/embodiment-3: camera lens, 4 elements, 5.16 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.16 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.0077, 0.7, (1.508, 64.2)),  # 1
    (2.8716, 0.554, None),
    (2.9868, 1.429, (1.787, 46.6)),
    (39.6058, 0.228, None),
    (INF, 1.276, None),  # 5: stop
    (-3.4917, 2.314, (1.535, 56)),
    (-1.3621, 0.418, None),
    (INF, -0.368, None),
    (3.4051, 0.666, (1.634, 20.4)),
    (1.4518, 1.0, None),  # 10
    (INF, 0.7, (1.508, 64.2)),
    (INF, 1.523, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.6862, -6.01982342e-03, -7.76549868e-03, 2.59792479e-03, -4.96877501e-04),
    7: (-3.79178, -4.39902314e-02, 1.03397543e-02, -2.03696189e-03, 1.74659109e-04),
    9: (-16.8719, -9.07710034e-03, 2.23083866e-03, -2.5174074e-04, 1.34331896e-05),
    10: (-6.60047, -1.71422336e-02, 3.02282724e-03, -3.41524099e-04, 1.74883312e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-3")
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
