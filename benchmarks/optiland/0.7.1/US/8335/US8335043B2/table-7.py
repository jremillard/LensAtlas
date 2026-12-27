"""US8335043B2/table-7: miniature camera lens, 5 elements, 6.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.881319, 1.601, (1.543, 56.5)),  # 1
    (1.162714, 1.665, None),
    (14.305028, 0.577, (1.544, 55.9)),
    (-944.672579, 0.087, None),
    (INF, 0.07, None),  # 5: stop
    (2.913857, 1.053, (1.517, 64.2)),
    (-3.178829, 0.229, None),
    (-13.781118, 0.771, (1.65, 21.4)),
    (5.468007, 0.967, None),
    (3.255871, 0.885, (1.514, 56.8)),  # 10
    (2.817421, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.455, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.1026, 3.82257e-02, -7.62674e-03, 5.03862e-04, -1.78612e-05),
    2: (-1.26088, 3.47337e-02, -1.00008e-02, 2.2862e-03, 4.86611e-04),
    3: (48.0563, 1.20676e-02, 3.48475e-03, 3.02566e-03, -3.39618e-04),
    4: (-90.0, 1.33734e-03, 9.51573e-03, -3.49397e-03, 2.45173e-03),
    8: (78.9805, -4.42173e-02, -2.93712e-03, 3.13982e-03, 2.26982e-04),
    9: (-68.4455, -9.23685e-03, -7.96069e-03, 2.29393e-03, -1.90621e-05),
    10: (-56.3255, -1.55171e-02, 4.59552e-03, -8.30147e-04, -2.61913e-06),
    11: (-100.0, -7.39478e-02, 1.7838e-02, -2.06466e-03, 1.15543e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8335043B2/table-7")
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
