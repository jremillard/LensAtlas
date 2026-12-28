"""US10775593B2/table-2: miniature camera lens, 5 elements, 3.545 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.545 / 1.7
HALF_FIELD = 41.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.404, None),  # 1: stop
    (1.393, 0.591, (1.5441, 56.12)),
    (5.281, 0.088, None),
    (56.048, 0.145, (1.847, 23.8)),
    (7.687, 0.44, None),  # 5
    (-8.5, 0.162, (2.024, 20.41)),
    (-10.017, 0.271, None),
    (-5.209, 0.927, (1.5441, 56.12)),
    (-1.055, 0.409, None),
    (-3.417, 0.368, (1.5352, 56.12)),  # 10
    (1.691, 0.345, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.527, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.028359, -9.3073e-03, 7.0339e-02, -2.0042e-01, 3.4992e-01, -3.8483e-01, 2.5511e-01, -8.5458e-02),
    3: (-49.67, -5.3259e-05, -1.5592e-01, 6.5302e-01, -1.3708e+00, 1.6481e+00, -1.0831e+00, 2.9039e-01),
    4: (99.262, 4.4577e-03, 1.1755e-01, -2.6995e-02, -6.1165e-02, 7.6007e-02, -1.121e-02, -1.1773e-02),
    5: (51.118, 6.9402e-03, 6.6155e-01, -3.1896e+00, 9.8188e+00, -1.704e+01, 1.5564e+01, -5.83e+00),
    6: (89.693, -1.9974e-01, 3.2743e-01, -1.7652e+00, 5.5268e+00, -1.0149e+01, 9.8174e+00, -3.7779e+00),
    7: (60.475, -1.4955e-01, -1.6676e-02, 1.5042e-01, -3.8833e-01, 4.4046e-01, -1.7824e-01, 1.604e-02),
    8: (6.0614, -7.6357e-02, 7.1409e-02, -7.4963e-02, 6.0451e-02, -2.3894e-02, 4.3796e-03, -2.8409e-04),
    9: (-0.84423, 1.4336e-01, -1.3785e-01, 1.0556e-01, -4.3144e-02, 1.0729e-02, -1.5337e-03, 8.6578e-05),
    10: (-10.402, -7.5184e-02, 2.7208e-02, -3.2657e-03, 2.4385e-04, -5.5453e-05, 9.4071e-06, -5.2616e-07),
    11: (-10.839, -5.9307e-02, 2.3382e-02, -7.9781e-03, 1.761e-03, -2.4027e-04, 1.8795e-05, -6.3318e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10775593B2/table-2")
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
