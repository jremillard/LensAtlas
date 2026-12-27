"""US8462449B2/embodiment-3: miniature camera lens, 3 elements, 4.39 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.135, None),  # 1: stop
    (1.76061, 0.635, (1.517, 64.2)),
    (11.8343, 0.711, None),
    (-0.52559, 0.291, (1.634, 23.8)),
    (-0.80534, 0.05, None),  # 5
    (3.8689, 1.443, (1.544, 55.9)),
    (-5.0599, 1.1, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 1.271, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-9.14103, 1.63739e-01, -1.79024e-01, 1.31365e-01, -9.63247e-02, 9.24424e-03),
    3: (134.758, -7.78227e-02, -2.075e-01, 2.02061e-01, -1.82592e-01, 0.0),
    4: (-1.21765, 8.75891e-02, -6.34442e-02, 3.8766e-01, -1.01609e-01, -2.12892e-01),
    5: (-1.35828, -4.93372e-02, 3.1529e-01, -7.49957e-02, 3.97755e-02, -3.76869e-02),
    6: (-74.5242, -1.25879e-02, 5.16175e-03, -1.44615e-03, 2.93241e-04, -3.51199e-05),
    7: (-1.0, -1.33268e-02, 3.17506e-04, 6.33543e-05, -5.10778e-05, 1.07695e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8462449B2/embodiment-3")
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
