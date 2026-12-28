"""US10746965B2/embodiment-4: miniature camera lens, 6 elements, 3.56 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.56 / 2.06
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.315, None),  # 1: stop
    (1.263, 0.526, (1.54392, 55.9)),
    (7.073, 0.049, None),
    (11.517, 0.22, (1.6612, 20.3)),
    (3.163, 0.393, None),  # 5
    (101.481, 0.216, (1.6612, 20.3)),
    (18.699, 0.216, None),
    (-3.931, 0.656, (1.54392, 55.9)),
    (-1.473, 0.599, None),
    (3.679, 0.34, (1.53463, 56.3)),  # 10
    (1.2, 0.223, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.05, (1.5768, 31.5)),
    (12.686, 0.429, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    2: (0.0, -4.2094e-02, 4.6624e-01, -2.7403e+00, 9.2003e+00, -1.5952e+01, 5.8714e+00, 2.9697e+01, -5.8849e+01, 4.6167e+01, -1.393e+01),
    3: (0.0, -2.609e-02, 2.4361e-01, -1.3657e+00, 3.6847e+00, -5.2671e+00, 3.1788e+00, 6.9575e-01, -3.6806e-01, -2.4628e+00, 1.5802e+00),
    4: (0.0, 2.0036e-02, -1.1964e-01, 4.8177e-01, -8.9433e-01, -6.7663e-01, 1.1079e+01, -3.247e+01, 4.8329e+01, -3.7586e+01, 1.2001e+01),
    5: (0.0, -1.2705e-02, 1.3458e-01, -1.56e-01, 1.1309e+00, -9.7413e+00, 4.6849e+01, -1.2044e+02, 1.7404e+02, -1.3386e+02, 4.3057e+01),
    6: (0.0, -2.1765e-02, -6.5903e-02, -1.0631e+00, 1.1452e+00, 1.2384e+01, -6.4382e+01, 1.4543e+02, -1.7887e+02, 1.1734e+02, -3.2205e+01),
    7: (0.0, 1.9625e-02, -4.6706e-01, 1.074e+00, -1.5444e+00, -3.8419e+00, 2.1668e+01, -4.38e+01, 4.6714e+01, -2.5452e+01, 5.5075e+00),
    8: (0.0, -9.3068e-02, 6.8439e-01, -2.3909e+00, 3.85e-01, 1.9632e+01, -6.0861e+01, 8.8738e+01, -7.0142e+01, 2.893e+01, -4.8909e+00),
    9: (-0.29317, -1.3439e-01, 8.5121e-01, -3.2006e+00, 6.9464e+00, -8.5337e+00, 5.6198e+00, -1.45e+00, -2.2447e-01, 1.5272e-01, -8.5378e-03),
    10: (0.0, 2.2804e-01, -1.8122e+00, 2.9477e+00, -2.4561e+00, 4.6388e-01, 1.2272e+00, -1.3426e+00, 6.2652e-01, -1.4168e-01, 1.2495e-02),
    11: (-12.305, 1.5699e-01, -3.2244e-01, -3.4759e-01, 1.6273e+00, -2.3973e+00, 2.0099e+00, -1.0461e+00, 3.349e-01, -6.0694e-02, 4.7923e-03),
    14: (0.0, 9.9928e-02, -3.0668e-01, 3.765e-01, -3.7361e-01, 3.1173e-01, -1.7808e-01, 6.0581e-02, -1.072e-02, 6.6026e-04, 2.431e-05),
}  # fmt: skip

ELEMENTS = {6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10746965B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
