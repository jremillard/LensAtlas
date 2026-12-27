"""US11579412B2/embodiment-8: miniature camera lens, 8 elements, 8.13 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.13 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.829, None),  # 1: stop
    (3.491, 1.022, (1.613, 59)),
    (-100.0, 0.035, None),
    (-376.427, 0.33, (1.583, 30.2)),
    (5.193, 0.326, None),  # 5
    (14.839, 0.549, (1.566, 37.4)),
    (41.383, 0.103, None),
    (INF, 0.507, None),
    (-54.436, 0.36, (1.704, 14.2)),
    (34.115, 0.096, None),  # 10
    (-431.056, 0.968, (1.544, 56)),
    (-14.71, 0.54, None),
    (10.476, 0.46, (1.583, 30.2)),
    (22.771, 0.652, None),
    (4.766, 0.778, (1.544, 56)),  # 15
    (6.078, 1.545, None),
    (-5.055, 0.645, (1.559, 40.4)),
    (21.114, 0.257, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.358, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2549, -9.0446e-04, 2.2065e-04, -4.0537e-05, -6.8005e-05, 3.4612e-05, -6.7951e-06, 4.9321e-07, 0.0, 0.0),
    3: (-90.0, 2.4171e-02, -1.4186e-02, 5.2303e-03, -1.0097e-03, 8.642e-05, -6.7448e-07, -1.5958e-07, 0.0, 0.0),
    4: (0.0, 3.1515e-02, -2.0772e-02, 8.6641e-03, -1.9744e-03, 2.3218e-04, -1.1134e-05, 0.0, 0.0, 0.0),
    5: (0.0, 9.6055e-03, -8.8614e-03, 5.88e-03, -2.2406e-03, 4.9474e-04, -4.5397e-05, 0.0, 0.0, 0.0),
    6: (-89.945, 3.8666e-03, -2.1668e-03, 1.4873e-03, -7.1893e-04, 3.9369e-04, -1.5372e-04, 4.3344e-05, -6.9018e-06, 4.3026e-07),
    7: (0.0, -2.8945e-03, 5.3749e-04, -1.0088e-03, 1.131e-03, -6.2235e-04, 2.0876e-04, -3.7152e-05, 2.7238e-06, 0.0),
    9: (0.0, -2.3218e-02, 6.8379e-03, -1.1205e-02, 9.5546e-03, -5.2947e-03, 1.8972e-03, -4.1968e-04, 5.1838e-05, -2.7424e-06),
    10: (0.0, -2.8288e-02, 1.0752e-02, -8.2444e-03, 3.9084e-03, -1.165e-03, 2.2734e-04, -2.9869e-05, 2.5191e-06, -1.0068e-07),
    11: (70.971, -1.764e-02, 9.514e-03, -5.065e-03, 1.8218e-03, -3.5832e-04, 2.0245e-05, 4.1073e-06, -6.8646e-07, 2.944e-08),
    12: (0.0, -1.3169e-02, 9.5378e-04, -5.787e-04, 4.283e-04, -1.6753e-04, 3.834e-05, -5.423e-06, 4.2758e-07, -1.3885e-08),
    13: (0.0, -1.045e-02, 2.7474e-03, -1.6769e-03, 3.5735e-04, -3.1999e-05, 3.9576e-07, 9.6705e-08, -3.7376e-09, 0.0),
    14: (0.0, -1.7523e-02, 7.9075e-03, -3.1255e-03, 6.5457e-04, -7.7097e-05, 5.3775e-06, -2.2076e-07, 4.9182e-09, -4.5638e-11),
    15: (-0.47595, -3.2241e-02, 4.8141e-03, -9.6253e-04, 1.3834e-04, -1.1947e-05, 6.3124e-07, -2.0278e-08, 3.6603e-10, -2.8547e-12),
    16: (0.0, -1.9241e-02, 1.415e-03, -1.4898e-04, 1.5359e-05, -9.282e-07, 2.5295e-08, 8.8144e-11, -1.9993e-11, 3.0731e-13),
    17: (-1.0, -1.1426e-02, 1.4806e-03, -1.8119e-04, 2.0856e-05, -1.4877e-06, 6.2734e-08, -1.5528e-09, 2.1018e-11, -1.2072e-13),
    18: (0.0, -9.9457e-03, 9.7519e-04, -7.4125e-05, 3.8217e-06, -1.2243e-07, 1.9177e-09, 2.9238e-12, -4.9263e-13, 4.4147e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11579412B2/embodiment-8")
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
