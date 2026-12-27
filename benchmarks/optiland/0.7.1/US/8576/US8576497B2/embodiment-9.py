"""US8576497B2/embodiment-9: miniature camera lens, 5 elements, 5.02 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.02 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.0185, 0.6, (1.544, 55.9)),  # 1
    (1.67683, 2.361, None),
    (5.4491, 1.95, (1.544, 55.9)),
    (-14.9662, -0.06, None),
    (INF, 0.12, None),  # 5: stop
    (3.8475, 1.169, (1.544, 55.9)),
    (-55.186, 0.572, None),
    (12.4821, 0.36, (1.65, 21.4)),
    (2.9278, 0.2, None),
    (3.4676, 0.531, (1.544, 55.9)),  # 10
    (66.6667, 3.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.607, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.929133, 1.17727e-03, -1.10551e-03, 1.1058e-04, -4.42622e-06, 0.0, 0.0),
    2: (-0.911122, 2.16624e-02, 1.92189e-03, -4.75319e-04, 1.26223e-04, 0.0, 0.0),
    3: (0.0, 4.82158e-03, 3.53084e-04, -9.00336e-05, 2.81596e-05, 0.0, 0.0),
    4: (-50.2582, -1.39527e-03, 1.34832e-03, -2.20979e-04, 0.0, 0.0, 0.0),
    6: (-0.208482, -1.83611e-03, 7.2753e-04, -1.60037e-04, 6.23662e-05, 0.0, 0.0),
    7: (745.0, -1.56e-02, -3.35e-04, 2.56e-04, 1.93065e-04, -1.09174e-05, -1.35234e-06),
    8: (5.18339, -4.33061e-02, 5.94513e-03, -7.67586e-04, -9.96052e-05, 0.0, 0.0),
    9: (-5.54796, -1.50658e-02, 1.35097e-03, 9.33714e-04, -7.83222e-05, 0.0, 0.0),
    10: (-1.0, 6.9627e-03, -2.25148e-04, 1.27976e-04, 0.0, 0.0, 0.0),
    11: (-55.0508, 2.3738e-02, 5.2527e-03, -1.73532e-03, 8.52158e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8576497B2/embodiment-9")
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
