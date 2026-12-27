"""US12061321B2/embodiment-1: miniature camera lens, 7 elements, 6.694 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.694 / 1.95
HALF_FIELD = 42.495

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.74, None),  # 1: stop
    (2.357, 0.945, (1.4959, 81.65)),
    (8.632, 0.174, None),
    (42.106, 0.31, (1.6359, 23.82)),
    (14.75, 0.474, None),  # 5
    (-9.075, 0.474, (1.5438, 56.03)),
    (-10.081, 0.03, None),
    (27.143, 0.38, (1.67, 19.39)),
    (33.809, 0.744, None),
    (-4769.571, 0.423, (1.5661, 37.71)),  # 10
    (62.336, 0.313, None),
    (3.151, 0.552, (1.5438, 56.03)),
    (6.345, 1.091, None),
    (-10.913, 0.623, (1.5438, 56.03)),
    (3.802, 0.335, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.524, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.24901, -9.8128e-03, 3.5448e-02, -7.8928e-02, 1.0209e-01, -8.086e-02, 3.9773e-02, -1.1853e-02, 1.9605e-03, -1.3831e-04),
    3: (0.0, -1.0208e-02, 2.8173e-02, -6.1162e-02, 8.661e-02, -7.7653e-02, 4.412e-02, -1.5421e-02, 3.0318e-03, -2.5688e-04),
    4: (0.0, -1.2851e-02, 3.2931e-02, -6.3597e-02, 9.1658e-02, -8.5114e-02, 5.0374e-02, -1.835e-02, 3.7622e-03, -3.319e-04),
    5: (0.0, -6.7161e-03, 3.2226e-02, -8.6491e-02, 1.6287e-01, -1.8777e-01, 1.3298e-01, -5.631e-02, 1.3067e-02, -1.2708e-03),
    6: (0.0, -1.222e-02, -3.8252e-02, 9.297e-02, -1.4645e-01, 1.4689e-01, -9.4427e-02, 3.7419e-02, -8.2906e-03, 7.8749e-04),
    7: (0.0, -9.8426e-02, 7.3503e-02, 4.359e-03, -9.0652e-02, 1.1233e-01, -7.2963e-02, 2.7115e-02, -5.4014e-03, 4.4613e-04),
    8: (0.0, -1.0359e-01, 8.6696e-02, -8.0298e-02, 7.2335e-02, -5.6829e-02, 3.1445e-02, -1.1197e-02, 2.3017e-03, -2.0652e-04),
    9: (0.0, -3.0177e-02, -2.0526e-03, 3.2367e-03, -2.2045e-04, -1.4454e-03, 8.9763e-04, -2.4783e-04, 3.4962e-05, -1.9042e-06),
    10: (0.0, -5.4917e-03, 2.3985e-04, -3.3362e-03, 3.665e-03, -2.0233e-03, 6.2715e-04, -1.1309e-04, 1.1004e-05, -4.4126e-07),
    11: (0.0, -3.7637e-02, 1.0828e-02, -2.1296e-03, 5.3228e-04, -1.4025e-04, 2.3732e-05, -2.2447e-06, 1.0833e-07, -2.0504e-09),
    12: (-0.75779, -2.7529e-02, -3.4593e-03, 9.2369e-04, -1.4962e-04, 2.7175e-05, -3.2182e-06, 2.0573e-07, -6.552e-09, 8.0725e-11),
    13: (0.0, 1.7835e-02, -1.6114e-02, 4.2356e-03, -6.93e-04, 7.6284e-05, -5.6037e-06, 2.5925e-07, -6.6762e-09, 7.1104e-11),
    14: (0.0, -4.9541e-02, 1.3737e-02, -2.1636e-03, 2.323e-04, -1.7436e-05, 8.9914e-07, -3.0275e-08, 5.9801e-10, -5.2498e-12),
    15: (-16.58, -2.7318e-02, 5.8127e-03, -9.2259e-04, 1.019e-04, -7.8142e-06, 4.0821e-07, -1.382e-08, 2.7269e-10, -2.3722e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12061321B2/embodiment-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
