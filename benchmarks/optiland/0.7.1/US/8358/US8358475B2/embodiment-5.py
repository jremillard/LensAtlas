"""US8358475B2/embodiment-5: miniature camera lens, 4 elements, 3.31 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.31 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.49555, 0.491, (1.544, 55.9)),  # 1
    (2.98653, 0.071, None),
    (INF, 0.005, None),  # 3: stop
    (1.90937, 0.359, (1.544, 55.9)),
    (6.0269, 0.855, None),  # 5
    (-1.22212, 0.413, (1.544, 55.9)),
    (-1.25872, 0.07, None),
    (1.37163, 0.759, (1.544, 55.9)),
    (1.17538, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.38182, -4.41652e-02, -4.35099e-03, 6.87866e-02, -2.80647e-01, 2.87005e-01, -4.96093e-02, -9.27377e-02),
    2: (9.6763, -4.51161e-01, 8.85396e-02, 1.60481e-01, -4.94451e-01, 3.62039e-01, -2.8346e-01, 1.96849e-01),
    4: (5.4267, -4.85966e-01, -1.39199e-01, 1.24401e-01, -9.82581e-01, 5.3744e-01, -5.16978e-01, 5.99524e-01),
    5: (-1.0, -2.69095e-02, -4.04797e-01, 6.28661e-01, -8.45773e-01, 3.62419e-01, 2.75226e-01, -2.09722e-01),
    6: (-14.2737, -4.46437e-01, 5.44213e-01, -5.81761e-01, 3.43269e-01, -8.56564e-02, 1.16742e-02, -3.50206e-02),
    7: (-0.599452, -1.53163e-01, 2.14348e-01, -1.58508e-01, 1.14047e-01, 1.02177e-02, -4.06413e-02, 1.08455e-02),
    8: (-12.9161, -9.37247e-02, 3.71949e-02, -6.27375e-03, 4.91144e-04, -7.63461e-05, -2.41887e-05, 6.13301e-06),
    9: (-5.0343, -7.06039e-02, 2.11793e-02, -5.99503e-03, 9.80392e-04, -3.54497e-05, -1.2708e-05, 1.02081e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358475B2/embodiment-5")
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
