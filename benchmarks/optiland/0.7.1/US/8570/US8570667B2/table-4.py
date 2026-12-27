"""US8570667B2/table-4: miniature camera lens, 3 elements, 4.24 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.276, None),  # 1: stop
    (-8.546, 1.066, (1.53, 55.8)),
    (-1.40531, 0.948, None),
    (-0.50652, 0.359, (1.634, 23.8)),
    (-1.0204, 0.101, None),  # 5
    (1.75425, 1.154, (1.53, 55.8)),
    (-15.2875, 1.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.429, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -7.66142e-02, -1.00968e-01, 1.79669e-01, -3.18507e-01, -1.20045e-01, 3.54767e-01, 7.37143e-03),
    3: (-0.378698, -2.38672e-02, -3.16739e-02, 1.66252e-02, 1.71306e-02, -2.77641e-02, -1.26604e-03, 0.0),
    4: (-1.78938, -2.81569e-02, 4.83917e-02, 1.06675e-02, -7.68467e-03, 6.21862e-04, 7.49865e-05, 0.0),
    5: (-2.78425, -1.30532e-02, 1.945e-02, -3.26108e-03, 1.7284e-04, 3.33097e-04, -5.73773e-05, 0.0),
    6: (-11.6625, 1.56492e-02, -1.436e-03, -5.91796e-04, 2.95659e-05, 1.13128e-05, -9.69373e-07, 0.0),
    7: (-1.0, 4.12032e-02, -4.16126e-03, -2.40254e-04, -1.01094e-04, 3.94304e-05, -3.02487e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8570667B2/table-4")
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
