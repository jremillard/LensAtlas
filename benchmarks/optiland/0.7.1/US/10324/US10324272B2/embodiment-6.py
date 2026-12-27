"""US10324272B2/embodiment-6: miniature camera lens, 7 elements, 6.16 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.16 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.654, None),  # 1: stop
    (1.537, 1.057, (1.544, 56)),
    (-14.491, 0.115, None),
    (-18.58, 0.22, (1.639, 23.3)),
    (3.269, 0.441, None),  # 5
    (71.366, 0.22, (1.535, 55.8)),
    (7.725, 0.304, None),
    (68.089, 0.259, (1.639, 23.3)),
    (-15.202, 0.124, None),
    (-12.217, 0.22, (1.535, 55.8)),  # 10
    (-155.931, 0.711, None),
    (-9.848, 0.22, (1.544, 56)),
    (4.761, 0.137, None),
    (-18.619, 0.697, (1.639, 23.5)),
    (-14.553, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11642, 6.6285e-03, -6.4338e-03, 1.4333e-02, -1.0502e-02, 3.8258e-03, 0.0, 0.0),
    3: (-26.582, -1.9071e-02, -5.1092e-03, 2.043e-01, -3.381e-01, 2.3309e-01, -6.1101e-02, 0.0),
    4: (-73.778, -1.0358e-01, 1.9822e-01, 1.3372e-01, -5.4657e-01, 4.8759e-01, -1.5344e-01, 0.0),
    5: (-2.2676, -4.8163e-02, 2.837e-01, -6.1567e-02, -1.0399e-01, 1.1429e-01, 0.0, 0.0),
    6: (-87.819, -6.1969e-03, 8.31e-02, 1.3465e-01, -2.3036e-01, 1.5425e-01, -4.0283e-02, 0.0),
    7: (41.689, -1.8156e-02, 4.9744e-02, 6.5826e-02, -1.239e-01, 8.2898e-02, -2.5792e-02, 0.0),
    8: (-89.694, -3.8897e-02, -2.3033e-03, 4.6351e-03, -1.3335e-03, -2.3329e-04, -3.292e-03, 0.0),
    9: (83.766, 1.574e-02, 7.0736e-03, 2.8411e-03, 5.8614e-04, 2.3853e-04, 4.7706e-04, 0.0),
    10: (7.8291, 1.392e-02, 2.0079e-03, 4.3594e-04, 7.3163e-04, -3.3389e-05, -4.773e-04, 0.0),
    11: (90.0, -1.2978e-02, 6.6686e-03, 4.3277e-03, 5.6449e-04, -2.6037e-04, -3.4795e-04, 0.0),
    12: (32.088, -1.7245e-01, -3.6749e-02, 7.8726e-02, -3.5859e-02, 3.0063e-03, 1.6628e-03, -2.0758e-04),
    13: (1.3448, -1.7786e-01, 3.5165e-02, 3.0716e-02, -2.7489e-02, 8.8678e-03, -1.3699e-03, 8.5992e-05),
    14: (90.0, -1.1048e-01, 9.6861e-02, -4.8853e-02, 1.3985e-02, -2.332e-03, 2.2385e-04, -9.5409e-06),
    15: (47.99, -1.3706e-01, 7.7647e-02, -3.1883e-02, 8.0432e-03, -1.1717e-03, 9.1219e-05, -3.2845e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10324272B2/embodiment-6")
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
