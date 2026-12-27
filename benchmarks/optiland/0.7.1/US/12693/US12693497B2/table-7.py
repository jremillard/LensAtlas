"""US12693497B2/table-7: miniature camera lens, 7 elements, 6.226 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.226 / 1.59
HALF_FIELD = 43.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.926, None),  # 1: stop
    (2.6, 0.903, (1.5806, 60.08)),
    (6.395, 0.292, None),
    (6.745, 0.291, (1.67, 19.39)),
    (5.186, 0.539, None),  # 5
    (-75.734, 0.378, (1.5444, 55.82)),
    (-26.91, 0.198, None),
    (17.674, 0.461, (1.67, 19.39)),
    (9.614, 0.463, None),
    (30.934, 0.603, (1.5661, 37.71)),  # 10
    (10.209, 0.23, None),
    (2.133, 0.647, (1.5444, 55.82)),
    (6.444, 1.247, None),
    (-4.9, 0.639, (1.5346, 55.69)),
    (4.642, 0.31, None),  # 15
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.17673, 8.964e-04, 4.5461e-03, -6.6076e-03, 6.6582e-03, -4.0991e-03, 1.5798e-03, -3.7137e-04, 4.8789e-05, -2.7548e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-18.82, 3.8829e-03, -1.1439e-03, -1.2465e-04, 3.3356e-04, -2.8579e-04, 1.3686e-04, -3.7008e-05, 5.5509e-06, -3.7574e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-17.991, -8.1296e-03, 8.3606e-04, -2.0685e-03, 3.7555e-03, -2.5085e-03, 9.7796e-04, -2.2195e-04, 2.6369e-05, -1.2355e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.2245, -1.4512e-03, 6.9e-04, 7.195e-03, -1.138e-02, 1.2402e-02, -7.9903e-03, 3.0673e-03, -6.4418e-04, 5.7561e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.8656, 2.7004e-03, -9.5345e-03, 1.0636e-02, -1.0764e-02, 7.142e-03, -3.001e-03, 7.8903e-04, -1.1831e-04, 7.7409e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.825, -1.5331e-02, 1.1923e-03, -8.2878e-03, 1.1855e-02, -1.0493e-02, 5.5967e-03, -1.7674e-03, 3.0776e-04, -2.3359e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (91.787, -5.7618e-02, 1.9099e-02, -3.1145e-02, 3.2521e-02, -2.245e-02, 9.7889e-03, -2.6088e-03, 3.8985e-04, -2.5447e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-83.074, -3.592e-02, 1.4708e-02, -1.8484e-02, 1.492e-02, -7.9554e-03, 2.7022e-03, -5.589e-04, 6.3725e-05, -3.0286e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (98.204, -4.1145e-02, 2.8109e-02, -1.8422e-02, 8.7364e-03, -3.0018e-03, 6.938e-04, -1.0138e-04, 8.3926e-06, -2.9674e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-99.0, -1.0822e-01, 4.9728e-02, -1.8746e-02, 5.7869e-03, -1.3511e-03, 2.1744e-04, -2.1949e-05, 1.2324e-06, -2.925e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.7434, -3.0093e-03, -2.1783e-04, -1.8332e-03, 4.5128e-04, -4.5697e-05, 2.315e-06, -5.4124e-08, 2.3096e-10, 7.6796e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-87.215, 6.5191e-02, -2.5372e-02, 4.588e-03, -4.8725e-04, 2.9654e-05, -7.9033e-07, -1.1814e-08, 1.2556e-09, -2.2102e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.67344, -4.7505e-02, 2.0963e-02, -4.6716e-03, 7.3098e-04, -9.015e-05, 9.1124e-06, -7.3938e-07, 4.6039e-08, -2.1036e-09, 6.7422e-11, -1.4264e-12, 1.7836e-14, -9.9705e-17, 2.3367e-23),
    15: (-33.458, -2.5779e-02, 5.5176e-03, -3.8768e-04, -9.9639e-05, 2.6484e-05, -2.8691e-06, 1.7307e-07, -5.6755e-09, 4.6601e-11, 4.3535e-12, -2.1963e-13, 5.223e-15, -6.8338e-17, 3.9754e-19),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693497B2/table-7")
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
