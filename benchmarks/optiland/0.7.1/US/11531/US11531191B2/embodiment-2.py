"""US11531191B2/embodiment-2: wide-angle lens, 8 elements, 7.1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2000.0
STOP = 1
EPD = 7.1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.562, None),  # 1: stop
    (3.216, 0.65, (1.545, 56.1)),
    (6.351, 0.378, None),
    (7.653, 0.335, (1.669, 19.5)),
    (4.696, 0.372, None),  # 5
    (INF, -0.298, None),
    (6.854, 0.659, (1.544, 56)),
    (169.29, 0.545, None),
    (-142.893, 0.567, (1.544, 56)),
    (-17.026, 0.433, None),  # 10
    (-4.241, 0.461, (1.587, 28.3)),
    (-6.854, 0.144, None),
    (3.891, 0.6, (1.544, 56)),
    (5.219, 0.724, None),
    (4.372, 0.654, (1.544, 56)),  # 15
    (15.306, 0.869, None),
    (36.289, 0.7, (1.534, 55.9)),
    (2.728, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.363, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.2595, -4.0393e-03, -3.2038e-04, -1.8102e-04, -9.3449e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.34154, -2.7551e-03, -5.5774e-04, 7.1532e-04, -3.2837e-04, 6.6669e-05, 0.0, 0.0, 0.0, 0.0),
    4: (-95.08, 2.3818e-03, -1.2403e-02, 7.9088e-03, -2.8995e-03, 6.3164e-04, -5.8816e-05, 0.0, 0.0, 0.0),
    5: (-10.74, -7.1266e-03, 1.2028e-03, 2.2406e-04, -5.3873e-04, 2.9075e-04, -4.1405e-05, 0.0, 0.0, 0.0),
    7: (0.0, -3.9079e-05, 3.7297e-04, 6.8069e-05, -6.3216e-04, 2.8651e-04, -3.248e-05, 0.0, 0.0, 0.0),
    8: (0.0, -3.5679e-03, 9.9308e-04, -9.0611e-04, 4.8003e-04, -1.6882e-04, 2.5235e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.5536e-02, 3.5679e-04, -2.9505e-03, 1.6837e-03, -5.6947e-04, 9.5269e-05, -5.2645e-06, 0.0, 0.0),
    10: (18.899, -3.8764e-03, -5.5829e-03, 8.7219e-04, -1.4824e-04, 4.5016e-05, -7.8159e-06, 6.3343e-07, 0.0, 0.0),
    11: (0.82476, 4.0558e-02, -2.5617e-02, 9.746e-03, -2.8073e-03, 6.9251e-04, -1.1817e-04, 1.124e-05, -4.4702e-07, 0.0),
    12: (1.7658, 2.2697e-02, -1.8526e-02, 5.8638e-03, -1.0793e-03, 1.4744e-04, -1.4519e-05, 8.4253e-07, -2.0615e-08, -2.5319e-11),
    13: (-15.37, 1.1279e-02, -4.8204e-03, 1.1199e-03, -2.0498e-04, 2.3015e-05, -1.5176e-06, 5.4234e-08, -7.9925e-10, 0.0),
    14: (-4.044, -1.7465e-02, 7.0653e-03, -1.8438e-03, 2.9151e-04, -3.1531e-05, 2.2836e-06, -1.0213e-07, 2.4987e-09, 0.0),
    15: (-1.0, 4.4905e-03, -4.9933e-03, 7.9119e-04, -1.33e-04, 1.6699e-05, -1.1992e-06, 4.7557e-08, -9.7938e-10, 8.2089e-12),
    16: (3.423, 2.2086e-02, -6.1364e-03, 5.5076e-04, -1.2132e-05, -1.5074e-06, 1.375e-07, -5.064e-09, 9.1195e-11, -6.5807e-13),
    17: (0.0, -4.6109e-02, 9.3695e-03, -9.6259e-04, 5.803e-05, -2.1452e-06, 4.779e-08, -5.6744e-10, 1.6279e-12, 3.4295e-14),
    18: (-6.8547, -2.3406e-02, 4.4617e-03, -5.3846e-04, 4.3256e-05, -2.363e-06, 8.6952e-08, -2.1038e-09, 3.1963e-11, -2.7603e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-2")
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
