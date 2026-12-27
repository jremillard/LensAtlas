"""US12436366B2/embodiment-6: camera lens, 5 elements, 15.47 mm, f/3.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 15.47 / 3.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.5, None),  # 1
    (5.0105, 1.67, (1.544, 56)),
    (-17.4954, 0.04, None),
    (57.2259, 0.619, (1.639, 23.5)),
    (8.3475, 0.149, None),  # 5
    (INF, 0.177, None),  # 6: stop
    (-11.6466, 0.488, (1.566, 37.4)),
    (-43.4783, 2.387, None),
    (-25.4505, 0.508, (1.686, 18.4)),
    (-21.5851, -0.004, None),  # 10
    (INF, 0.054, None),
    (2.2146, 0.613, (1.566, 37.4)),
    (2.0062, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 7.384, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.533648, -1.1928955e-03, -2.4495396e-04, 2.5796928e-05, -4.2853972e-06, 0.0, 0.0, 0.0),
    3: (37.7287, -2.0106744e-03, 1.0927104e-03, -5.8008631e-04, 1.0242606e-04, -5.9129825e-06, 0.0, 0.0),
    4: (-21.7902, -3.0506612e-03, 2.1188545e-03, -1.2193044e-03, 1.5760228e-04, 1.881982e-06, -1.0023691e-06, 0.0),
    5: (2.55903, -5.2836549e-03, 3.0679398e-03, -1.926713e-03, 1.4082419e-04, 5.7495322e-05, -7.5086155e-06, 0.0),
    7: (25.3289, 1.4599143e-03, 2.5618943e-03, -1.8121549e-03, 6.5756792e-04, -9.6574887e-05, 5.8847007e-06, 0.0),
    8: (-90.0, -2.7611056e-04, -5.2243233e-04, -4.3155019e-04, 4.8671795e-04, -1.139602e-04, 8.2090475e-06, 0.0),
    9: (-90.0, 5.3344154e-02, -3.9986746e-02, 1.9832609e-02, -8.2015678e-03, 2.2336761e-03, -3.5212159e-04, 2.4091798e-05),
    10: (-88.2598, 4.1011708e-02, -3.3269181e-02, 1.6495817e-02, -6.8422481e-03, 1.8706287e-03, -2.8732988e-04, 1.8761547e-05),
    12: (-2.97607, -4.2968138e-02, 7.2201242e-03, 1.0051016e-03, -1.5016149e-03, 5.8444249e-04, -1.0364774e-04, 7.1688688e-06),
    13: (-5.58355, -6.4794522e-03, -6.2091018e-03, 4.6316729e-03, -1.8118617e-03, 4.4404712e-04, -6.1692135e-05, 3.674744e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436366B2/embodiment-6")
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
