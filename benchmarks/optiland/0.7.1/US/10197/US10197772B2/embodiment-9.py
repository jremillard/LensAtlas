"""US10197772B2/embodiment-9: miniature camera lens, 5 elements, 3.82 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.82 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.934, 2.162, (1.883, 40.8)),  # 1
    (17.686, 3.187, None),
    (-6.504, 3.7, (1.544, 55.9)),
    (-3.961, 0.11, None),
    (-10.382, 2.484, (1.658, 50.9)),  # 5
    (-7.551, 0.365, None),
    (INF, 4.25, None),  # 7: stop
    (3.655, 2.128, (1.534, 55.9)),
    (-2.181, 0.23, None),
    (-1.087, 0.8, (1.639, 23.5)),  # 10
    (-2.845, 2.015, None),
    (INF, 0.55, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 1.323, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-36.424, 8.3097e-04, -5.5357e-06, 3.5969e-07, -9.9096e-09),
    2: (17.109, 1.1327e-03, -2.0941e-04, 2.1132e-05, -8.9367e-07),
    3: (-0.35556, -1.1848e-02, -4.7834e-06, 0.0, 0.0),
    4: (-0.27786, 4.5001e-03, 8.3893e-05, 0.0, 0.0),
    5: (-0.092679, 3.6104e-03, -1.3294e-04, 0.0, 0.0),
    6: (1.5445, -1.9589e-03, 7.6693e-05, 0.0, 0.0),
    8: (-1.9243, 8.0769e-04, -8.736e-04, 4.4401e-08, 4.9933e-06),
    9: (-9.8114, 4.469e-03, -2.1113e-03, 2.2659e-04, -3.0508e-06),
    10: (-4.5284, 3.2456e-02, -7.0952e-03, 7.9468e-04, -3.0929e-05),
    11: (-22.476, 4.6968e-02, -8.7426e-03, 7.6179e-04, -2.6658e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10197772B2/embodiment-9")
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
