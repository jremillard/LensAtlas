"""US11531191B2/embodiment-5: wide-angle lens, 8 elements, 6.99 mm, f/2. Optiland 0.7.1.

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
EPD = 6.99 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.523, None),  # 1: stop
    (3.016, 0.659, (1.529, 58.1)),
    (5.78, 0.316, None),
    (7.145, 0.335, (1.656, 21.3)),
    (4.464, 0.41, None),  # 5
    (INF, -0.358, None),
    (5.686, 0.692, (1.529, 58.1)),
    (-177.874, 0.59, None),
    (-301.205, 0.43, (1.669, 19.5)),
    (202.84, 0.459, None),  # 10
    (-4.328, 0.559, (1.566, 37.4)),
    (-4.323, 0.106, None),
    (4.382, 0.541, (1.544, 56)),
    (3.933, 0.757, None),
    (4.318, 0.677, (1.544, 56)),  # 15
    (21.778, 0.627, None),
    (13.925, 0.699, (1.534, 55.9)),
    (2.479, 0.8, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.371, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.50182, -2.1978e-03, -6.463e-04, -4.3385e-05, -4.3382e-05, -2.1956e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-4.4897, 1.4306e-03, -2.3696e-03, 1.2911e-03, -7.8537e-04, 1.2467e-04, -1.8196e-07, 0.0, 0.0, 0.0),
    4: (-0.94924, -1.6806e-02, -1.9341e-03, 3.3918e-03, -1.563e-03, 2.6479e-04, 3.545e-05, -9.5963e-06, 0.0, 0.0),
    5: (-10.254, 9.5793e-04, -7.8317e-03, 1.5076e-03, 1.4978e-03, -1.1367e-03, 3.5446e-04, -4.009e-05, 0.0, 0.0),
    7: (0.080163, 6.0575e-03, -2.7215e-03, -4.1085e-03, 4.4577e-03, -1.954e-03, 4.3179e-04, -3.7307e-05, 0.0, 0.0),
    8: (99.0, 2.3242e-04, -1.2842e-03, 2.9628e-03, -2.3007e-03, 9.8372e-04, -2.3491e-04, 2.4149e-05, 0.0, 0.0),
    9: (99.0, -2.227e-02, 2.2657e-03, -4.8938e-03, 2.3547e-03, -6.2373e-04, 6.7973e-05, -6.2532e-07, 0.0, 0.0),
    10: (-99.0, -1.1128e-02, -3.8575e-03, 3.0781e-03, -2.2292e-03, 9.0821e-04, -2.1193e-04, 2.6504e-05, -1.3122e-06, 0.0),
    11: (0.47211, 2.2268e-02, -1.1623e-02, 5.6177e-03, -1.8937e-03, 4.3657e-04, -6.5024e-05, 5.7144e-06, -2.3101e-07, 0.0),
    12: (-5.4982, 1.7568e-02, -1.6872e-02, 5.9457e-03, -1.345e-03, 2.2742e-04, -2.5189e-05, 1.5151e-06, -3.6823e-08, 0.0),
    13: (-12.693, 1.0001e-02, -2.6428e-03, 4.0171e-04, -1.5048e-04, 3.3192e-05, -3.9104e-06, 2.5286e-07, -8.4114e-09, 1.1195e-10),
    14: (-4.9577, -2.4035e-02, 1.3514e-02, -4.0379e-03, 6.8029e-04, -7.1616e-05, 4.7615e-06, -1.9236e-07, 4.2806e-09, -4.0062e-11),
    15: (-1.0199, 2.7629e-03, -5.1072e-03, 9.1489e-04, -1.5687e-04, 1.9077e-05, -1.3378e-06, 5.2269e-08, -1.0649e-09, 8.8396e-12),
    16: (8.1285, 2.5326e-02, -7.4254e-03, 7.9286e-04, -4.0146e-05, 5.9918e-07, 3.6185e-08, -2.0729e-09, 4.1682e-11, -3.0429e-13),
    17: (-0.053656, -4.6647e-02, 9.4215e-03, -1.0018e-03, 6.4434e-05, -2.6478e-06, 7.0278e-08, -1.1692e-09, 1.1113e-11, -4.6127e-14),
    18: (-6.3098, -2.257e-02, 3.8582e-03, -4.0113e-04, 2.6663e-05, -1.1683e-06, 3.3353e-08, -5.9317e-10, 5.9505e-12, -2.5712e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-5")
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
