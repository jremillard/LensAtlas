"""US12693497B2/table-11: miniature camera lens, 7 elements, 6.25 mm, f/1.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.25 / 1.59
HALF_FIELD = 43.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.82, None),  # 1: stop
    (2.568, 0.923, (1.5444, 55.82)),
    (6.86, 0.302, None),
    (6.364, 0.302, (1.67, 19.39)),
    (4.921, 0.537, None),  # 5
    (420.525, 0.404, (1.5444, 55.82)),
    (-30.84, 0.186, None),
    (17.951, 0.353, (1.67, 19.39)),
    (9.519, 0.54, None),
    (32.67, 0.65, (1.5661, 37.71)),  # 10
    (7.295, 0.214, None),
    (2.167, 0.639, (1.5444, 55.82)),
    (14.194, 1.182, None),
    (-4.819, 0.444, (1.5346, 55.69)),
    (4.344, 0.395, None),  # 15
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.17673, 6.4053e-04, 4.5269e-03, -6.6041e-03, 6.6645e-03, -4.0988e-03, 1.5798e-03, -3.7137e-04, 4.877e-05, -2.7643e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-18.82, 3.2123e-03, -9.3662e-04, -9.1436e-05, 3.3287e-04, -2.8804e-04, 1.3586e-04, -3.7159e-05, 5.5703e-06, -3.6597e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-17.991, -7.7679e-03, 9.1675e-04, -2.0624e-03, 3.7547e-03, -2.5137e-03, 9.8102e-04, -2.2246e-04, 2.6418e-05, -1.1918e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.2245, -3.5666e-03, 3.2222e-04, 7.2859e-03, -1.1365e-02, 1.2383e-02, -7.9988e-03, 3.0654e-03, -6.4339e-04, 5.8177e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.8656, -3.8291e-04, -1.0265e-02, 1.0432e-02, -1.0825e-02, 7.131e-03, -3.0016e-03, 7.9018e-04, -1.1754e-04, 7.7245e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.825, -1.3185e-02, 5.6257e-04, -8.4134e-03, 1.1833e-02, -1.0498e-02, 5.5943e-03, -1.7666e-03, 3.0845e-04, -2.3155e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (91.787, -5.5352e-02, 1.939e-02, -3.1115e-02, 3.2506e-02, -2.2439e-02, 9.7899e-03, -2.6085e-03, 3.8997e-04, -2.5209e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-83.074, -3.6272e-02, 1.5054e-02, -1.844e-02, 1.4923e-02, -7.9553e-03, 2.7025e-03, -5.5887e-04, 6.3734e-05, -3.0317e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (98.204, -3.9854e-02, 2.8302e-02, -1.8403e-02, 8.7421e-03, -3.0017e-03, 6.9382e-04, -1.0138e-04, 8.3931e-06, -2.9677e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-99.0, -1.0937e-01, 4.9769e-02, -1.8741e-02, 5.7868e-03, -1.3511e-03, 2.1744e-04, -2.1949e-05, 1.2325e-06, -2.9238e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.7434, -3.146e-03, -2.2945e-04, -1.833e-03, 4.5131e-04, -4.5695e-05, 2.3151e-06, -5.4125e-08, 2.308e-10, 7.6671e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-87.215, 6.556e-02, -2.5408e-02, 4.5893e-03, -4.8725e-04, 2.9652e-05, -7.9031e-07, -1.1817e-08, 1.2558e-09, -2.2078e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.67344, -4.7543e-02, 2.0966e-02, -4.6717e-03, 7.3098e-04, -9.015e-05, 9.1124e-06, -7.3938e-07, 4.6039e-08, -2.1036e-09, 6.7422e-11, -1.4264e-12, 1.7836e-14, -9.9705e-17, -6.559e-24),
    15: (-33.458, -2.5893e-02, 5.5329e-03, -3.8778e-04, -9.9652e-05, 2.6483e-05, -2.8691e-06, 1.7307e-07, -5.6755e-09, 4.6602e-11, 4.3535e-12, -2.1963e-13, 5.2229e-15, -6.834e-17, 3.9754e-19),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693497B2/table-11")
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
