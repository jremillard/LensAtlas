"""US10437010B2/embodiment-3: miniature camera lens, 7 elements, 3.872 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.872 / 2.15
HALF_FIELD = 37.475

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.08, None),  # 1: stop
    (-45.319, 0.22, (1.6613, 20.37)),
    (10.923, 0.025, None),
    (1.886, 0.55, (1.5352, 56.09)),
    (-13.742, 0.695, None),  # 5
    (14.866, 0.22, (1.6355, 23.97)),
    (5.266, 0.186, None),
    (-9.125, 0.31, (1.6447, 22.48)),
    (26.534, 0.303, None),
    (-2.508, 0.478, (1.882, 37.22)),  # 10
    (-1.143, 0.03, None),
    (11.045, 0.633, (1.755, 51.16)),
    (3.58, 0.06, None),
    (3.442, 0.253, (1.6713, 19.24)),
    (1.435, 0.84, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.7548e-02, -2.3448e-02, 1.0205e-02, -2.3478e-02, 5.6195e-02, -4.2867e-02, 8.0092e-03),
    3: (0.0, -2.3752e-02, -6.5048e-02, 7.0441e-02, 6.3561e-03, -7.5997e-02, 5.8355e-02, -1.4704e-02),
    4: (-0.10868, -1.7158e-02, -5.6437e-02, 9.6476e-02, -5.0565e-02, -7.6925e-02, 1.0856e-01, -4.8518e-02),
    5: (47.177, -2.9402e-02, 6.9083e-02, -1.6374e-01, 1.2946e-01, 2.0984e-02, -9.4133e-02, 3.2208e-02),
    6: (-72.139, -1.3e-01, -3.1952e-02, 4.279e-02, -9.4302e-03, -3.9147e-04, 4.7837e-03, -4.5536e-04),
    7: (0.0, -5.223e-02, -7.6236e-03, 2.2773e-02, 1.4733e-03, -6.4262e-03, -3.0394e-03, 2.8641e-03),
    8: (0.0, -2.3997e-02, 4.4991e-02, 2.7284e-03, -1.7846e-02, 4.2878e-03, 1.4306e-03, -8.0991e-04),
    9: (-133.51, -7.1991e-02, 3.0577e-02, -1.7348e-02, 7.4339e-03, -6.2193e-04, -1.4477e-03, 8.1882e-04),
    10: (0.50733, 2.1092e-02, 1.6212e-02, -3.4661e-03, -2.6348e-03, -5.0256e-04, 7.075e-04, -6.4409e-05),
    11: (-3.5054, -6.2077e-02, 4.351e-02, -4.175e-03, -5.3783e-05, -2.3084e-04, -7.8146e-05, 3.7129e-06),
    12: (0.0, -5.9753e-03, -1.516e-03, 1.0383e-04, 4.528e-05, -3.9643e-06, -1.7376e-06, 3.8415e-08),
    13: (-47.06, -9.7033e-03, -7.4494e-04, -1.5592e-04, -3.499e-05, 1.2774e-05, 3.4343e-07, -2.7074e-07),
    14: (-4.3462, -3.9856e-02, 3.9889e-03, -7.5449e-05, 3.1374e-05, 5.0762e-08, -1.1556e-06, 5.8149e-08),
    15: (-6.7242, -2.9155e-02, 3.9612e-03, -1.0274e-04, -1.0538e-05, 7.1505e-07, 3.5649e-08, -1.8378e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10437010B2/embodiment-3")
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
