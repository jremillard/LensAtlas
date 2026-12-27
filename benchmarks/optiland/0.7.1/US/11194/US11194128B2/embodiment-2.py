"""US11194128B2/embodiment-2: wide-angle lens, 7 elements, 3.44 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.44 / 2.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.948, 0.404, (1.614, 26)),  # 1
    (2.945, 0.215, None),
    (5.169, 0.25, (1.68, 18.4)),
    (5.306, 0.15, None),
    (INF, 0.083, None),  # 5: stop
    (-23.252, 0.55, (1.544, 56)),
    (-2.03, -0.113, None),
    (INF, 0.143, None),
    (4.036, 0.269, (1.656, 21.3)),
    (2.739, 0.383, None),  # 10
    (-15.153, 0.34, (1.607, 26.6)),
    (12.621, 0.204, None),
    (-3.062, 1.405, (1.544, 56)),
    (-0.999, 0.03, None),
    (2.036, 0.659, (1.607, 26.6)),  # 15
    (0.913, 1.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (1.9878, 7.7196e-03, -1.4746e-02, 1.5161e-02, -2.0472e-02, 1.1811e-02, -2.8645e-03, 0.0, 0.0, 0.0),
    2: (1.6612, -1.1454e-02, -1.368e-02, -8.7376e-02, 1.0601e-01, -5.238e-02, 9.4951e-03, 0.0, 0.0, 0.0),
    3: (-77.319, -1.9541e-02, -1.8147e-01, 1.6977e-01, 1.7992e-02, -7.152e-02, 2.3326e-02, 0.0, 0.0, 0.0),
    4: (24.713, -8.8867e-02, -1.258e-01, 2.8395e-01, -2.7622e-01, 2.0842e-01, -4.6328e-02, 0.0, 0.0, 0.0),
    6: (0.0, -2.5077e-02, -1.0276e-01, -1.0815e-02, 3.767e-01, -1.0711e+00, 9.074e-01, 0.0, 0.0, 0.0),
    7: (1.3922, -3.7161e-02, -2.0904e-01, 6.101e-01, -9.6026e-01, 7.5724e-01, -2.7226e-01, 0.0, 0.0, 0.0),
    9: (-27.783, -7.7448e-02, -1.1353e-01, 1.5504e-01, -5.4283e-02, -8.7706e-02, 1.0278e-01, -3.3139e-02, 0.0, 0.0),
    10: (-11.108, -9.8519e-03, -1.0086e-01, 1.3643e-01, -1.028e-01, 4.6118e-02, -1.1293e-02, 1.0328e-03, 0.0, 0.0),
    11: (83.691, -8.5821e-02, -2.3146e-02, 5.3431e-02, 5.3281e-03, -2.4278e-02, 9.9128e-03, -1.2906e-03, 0.0, 0.0),
    12: (27.313, -6.4356e-02, -2.8391e-02, 7.5317e-02, -8.5956e-02, 4.462e-02, -1.0272e-02, 8.616e-04, 0.0, 0.0),
    13: (-2.615, 2.2392e-02, -2.321e-02, 8.6241e-02, -1.0702e-01, 4.6136e-02, -1.4828e-03, -4.3157e-03, 1.1825e-03, -9.8338e-05),
    14: (-3.2618, -1.3911e-01, 9.8892e-02, -6.5358e-02, 3.8217e-02, -1.6076e-02, 4.4849e-03, -7.6522e-04, 7.1349e-05, -2.785e-06),
    15: (-0.77756, -1.007e-01, 4.3989e-02, -1.5441e-02, 3.562e-03, -5.3593e-04, 5.187e-05, -3.1016e-06, 1.0408e-07, -1.4986e-09),
    16: (-3.7258, -3.2431e-02, 1.3246e-02, -3.7648e-03, 6.6623e-04, -7.4163e-05, 5.1868e-06, -2.2133e-07, 5.2804e-09, -5.4231e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11194128B2/embodiment-2")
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
