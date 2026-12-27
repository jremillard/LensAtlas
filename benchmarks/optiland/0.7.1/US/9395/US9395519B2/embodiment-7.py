"""US9395519B2/embodiment-7: miniature camera lens, 6 elements, 5.02 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.02 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.145, 0.422, (1.544, 55.9)),  # 1
    (2.012, 0.058, None),
    (1.801, 0.529, (1.57, 57)),
    (35.744, 0.009, None),
    (INF, 0.041, None),  # 5: stop
    (68.75, 0.3, (1.639, 23.5)),
    (3.936, 0.664, None),
    (8.062, 0.398, (1.639, 23.5)),
    (8.609, 0.701, None),
    (9.201, 1.208, (1.57, 57)),  # 10
    (-1.436, 0.05, None),
    (-4.368, 0.45, (1.57, 57)),
    (1.361, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13983, -2.3124e-02, -2.2698e-03, 1.8069e-03, -4.9032e-03, -3.6837e-04, 2.9144e-03, -8.3079e-04),
    2: (-5.5598, -1.0332e-01, 2.4343e-02, 8.3875e-03, 7.9787e-03, -8.3822e-03, 2.905e-03, 7.071e-06),
    3: (-8.5113, 2.9122e-02, -1.1436e-01, 1.2437e-01, -4.9634e-02, 5.0324e-03, 1.527e-03, 1.7042e-07),
    4: (-1.0, -4.8303e-02, 6.3024e-02, -5.6175e-02, -5.3081e-03, 3.7898e-02, -2.0934e-02, 3.4646e-03),
    6: (90.0, -4.5611e-02, 1.3384e-01, -1.3707e-01, 6.6686e-02, -4.0774e-03, -5.1825e-03, 7.8428e-04),
    7: (9.2503, -1.6929e-02, 7.2348e-02, -9.9469e-02, 7.2624e-02, -2.4646e-02, 1.215e-03, 5.2802e-04),
    8: (10.92, -8.4711e-02, 9.3727e-02, -1.6978e-01, 1.8044e-01, -1.1504e-01, 3.9709e-02, -5.7245e-03),
    9: (16.412, -8.297e-02, 7.1166e-02, -9.3476e-02, 7.4627e-02, -3.5803e-02, 9.5109e-03, -1.0558e-03),
    10: (5.0501, -2.5637e-02, 2.2558e-02, -1.9157e-02, 7.3993e-03, -2.0435e-03, 3.6138e-04, -2.6545e-05),
    11: (-9.1952, -4.3336e-03, 3.7423e-02, -1.9304e-02, 4.1159e-03, -3.9265e-04, 9.3772e-06, 5.1289e-07),
    12: (0.90882, -1.4765e-02, 2.1342e-02, -7.143e-03, 1.382e-03, -1.5406e-04, 8.6717e-06, -1.7744e-07),
    13: (-9.359, -3.7977e-02, 1.3185e-02, -3.6532e-03, 6.209e-04, -5.9052e-05, 2.8695e-06, -5.552e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9395519B2/embodiment-7")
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
