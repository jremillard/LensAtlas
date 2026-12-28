"""US10698180B2/embodiment-3: wide-angle lens, 7 elements, 0.97 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.97 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.51, 1.0, (1.904, 31.4)),  # 1
    (3.097, 1.918, None),
    (-19.007, 0.884, (1.544, 55.9)),
    (1.696, 1.466, None),
    (-24.088, 1.67, (1.582, 30.2)),  # 5
    (-4.533, 1.203, None),
    (INF, 0.025, None),  # 7: stop
    (6.295, 3.22, (1.804, 46.6)),
    (-5.319, 0.041, None),
    (INF, 0.107, None),  # 10
    (4.203, 1.006, (1.639, 23.5)),
    (0.616, 0.03, (1.485, 53.2)),
    (0.59, 3.166, (1.544, 55.9)),
    (-2.182, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.2, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (17.963, 4.2822e-02, -8.8591e-03, 7.2321e-04, -2.1635e-05),
    4: (-0.80294, 1.0692e-01, 1.5522e-02, -1.0629e-02, -6.6888e-04),
    5: (-85.701, 1.4301e-02, -9.2035e-03, 5.0616e-03, -2.0591e-03),
    6: (5.6899, 3.3529e-03, 1.6321e-03, -2.5661e-03, 9.2501e-04),
    11: (-10.441, -1.9402e-02, 7.5481e-03, -4.4567e-03, 1.0117e-03),
    12: (-1.2074, -2.1637e-02, -4.3409e-02, 4.162e-02, -1.0811e-02),
    13: (-1.051, -9.9109e-02, -1.0289e-01, 1.0235e-01, -2.4403e-02),
    14: (-1.5327, -1.554e-03, 1.369e-02, -7.1278e-03, 1.2619e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698180B2/embodiment-3")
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
