"""US11262538B2/embodiment-7: miniature camera lens, 7 elements, 1.85 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.85 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.049, 0.95, (1.804, 46.6)),  # 1
    (3.237, 1.542, None),
    (7.88, 0.65, (1.544, 55.9)),
    (3.108, 2.002, None),
    (-2.615, 0.71, (1.544, 55.9)),  # 5
    (7.048, 0.386, None),
    (INF, -0.336, None),
    (2.656, 1.873, (1.582, 30.2)),
    (-2.757, 0.427, None),
    (INF, 0.372, None),  # 10: stop
    (14.742, 0.871, (1.639, 23.5)),
    (1.234, 0.03, (1.485, 53.2)),
    (1.142, 3.23, (1.544, 55.9)),
    (-2.91, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.633, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.0682, 5.201e-03, -1.7891e-03, 1.9485e-04, -7.2176e-06),
    4: (-1.9213, 1.0399e-02, -2.8216e-03, 2.4452e-04, 3.2255e-05),
    5: (-0.30021, 2.0303e-02, -5.4447e-03, 1.018e-03, -1.1445e-04),
    6: (-35.366, 3.8083e-02, -1.3645e-02, 9.6639e-04, 0.0),
    8: (-1.4367, 9.9618e-03, -3.5582e-03, 4.7984e-04, 0.0),
    9: (-4.5305, 5.8643e-03, 2.4719e-04, 4.5695e-04, 0.0),
    11: (41.76, 2.1997e-02, -1.2883e-02, 3.2395e-03, -4.0252e-04),
    12: (-0.85109, -1.4206e-02, -6.1092e-03, 1.2112e-04, -9.0798e-05),
    13: (-3.2158, 7.9724e-02, -1.7646e-02, 1.935e-04, 2.0976e-05),
    14: (-6.3266, -2.2822e-02, 5.7088e-03, -9.993e-04, 8.9125e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262538B2/embodiment-7")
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
