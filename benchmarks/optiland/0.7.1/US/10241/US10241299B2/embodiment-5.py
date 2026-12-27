"""US10241299B2/embodiment-5: miniature camera lens, 4 elements, 1.329 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 600.0
STOP = 1
EPD = 1.329 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.067, None),  # 1: stop
    (0.65717761, 0.325, (1.545, 55.96)),
    (8.979197625, 0.097, None),
    (-1.422865307, 0.21, (1.545, 55.96)),
    (-0.616904778, 0.056, None),  # 5
    (-0.353893307, 0.21, (1.642, 22.46)),
    (-0.41493791, 0.03, None),
    (0.849089121, 0.229, (1.642, 22.46)),
    (0.408052782, 0.099, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.03925526, -1.620391e-01, -6.42652e+00, 2.130092e+02, -4.220815e+03, 4.457354e+04, -2.631628e+05, 6.368479e+05),
    3: (110.6896, -1.547662e+00, -1.998224e+00, -2.696018e+02, 3.227346e+03, -2.206555e+04, 6.78204e+04, -2.84272e+04),
    4: (8.374418, -3.589866e+00, 1.10062e+01, -7.717802e+02, 1.170138e+04, -8.273742e+04, 3.17433e+05, -4.659187e+05),
    5: (-1.04402, -1.015161e+00, -3.531239e+01, 6.424481e+02, -5.587356e+03, 3.109404e+04, -1.029411e+05, 1.522332e+05),
    6: (-5.014467, -3.238962e+00, 2.379891e+01, -2.795082e+02, 7.013066e+03, -8.485975e+04, 4.432129e+05, -8.642727e+05),
    7: (-0.9846061, 3.016104e+00, -1.653534e+01, 1.39305e+02, -5.364754e+02, -2.513836e+02, 5.043128e+03, -5.097076e+02),
    8: (-9.875459, -6.640131e+00, 3.918441e+01, -1.688453e+02, -4.449741e+01, 4.547368e+03, -2.166284e+04, 3.399714e+04),
    9: (-7.073006, -2.650595e+00, 1.129569e+01, -3.999801e+01, 9.206871e+01, -1.330059e+02, 1.037496e+02, -3.268016e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241299B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
