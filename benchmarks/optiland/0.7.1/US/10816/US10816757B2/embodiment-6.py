"""US10816757B2/embodiment-6: camera lens, 5 elements, 4.879 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.879 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.5, 0.6, (1.7847, 25.7197)),  # 1
    (3.899803314, 3.253, None),
    (5.721586842, 2.026, (1.816, 46.5692)),
    (-37.04148058, 0.367, None),
    (INF, 2.394, None),  # 5: stop
    (-3.477619789, 1.15, (1.5112, 56.8)),
    (-2.822943449, 0.05, None),
    (6.311267775, 3.841, (1.7, 48.1099)),
    (-3.787878788, 0.001, None),
    (-3.787878788, 0.797, (1.9229, 18.8955)),  # 10
    (12.5, 0.27, None),
    (INF, 0.61, (1.517, 64.13)),
    (INF, 1.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (0.9960701, -2.499999e-03, -2.153521e-03, 2.598767e-03, -1.748486e-03, 6.299144e-04, -1.119857e-04, 7.875472e-06),
    7: (0.2820162, 9.472432e-03, -8.990167e-03, 6.555059e-03, -2.598665e-03, 5.975265e-04, -7.285253e-05, 3.753844e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816757B2/embodiment-6")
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
