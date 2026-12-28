"""US12216250B2/embodiment-5: wide-angle lens, 7 elements, 3.51 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.51 / 1.88
HALF_FIELD = 53.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.9025, 0.3325, (1.54, 56)),  # 1
    (13.3867, 0.6649, None),
    (2.5811, 0.5831, (1.54, 56)),
    (28.6348, 0.0449, None),
    (INF, 0.3187, None),  # 5: stop
    (-12.8055, 0.5403, (1.54, 56)),
    (-3.2269, 0.04, None),
    (-17.6454, 0.26, (1.67, 19.2)),
    (8.9767, 0.2278, None),
    (2.6792, 0.3001, (1.67, 19.2)),  # 10
    (2.7077, 0.3764, None),
    (-24.6515, 1.0654, (1.56, 46.6)),
    (-1.2258, 0.4819, None),
    (-8.8856, 0.4627, (1.62, 26.2)),
    (1.7262, 0.6001, None),  # 15
    (INF, 0.21, (1.51, 64.2)),
    (INF, 0.42, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (5.5659, 1.1727e-01, -6.4281e-02, 4.4194e-02, -2.5232e-02, 1.0343e-02, -2.8448e-03, 4.7819e-04, -4.3488e-05, 1.6185e-06),
    2: (63.1558, 1.5493e-01, -8.3308e-02, 8.2657e-02, -5.449e-02, 1.8015e-02, 2.7181e-03, -4.2593e-03, 1.0028e-03, -4.4097e-05),
    3: (0.0273, 2.6119e-02, -5.5197e-02, 1.8544e-01, -4.0334e-01, 5.4557e-01, -4.6599e-01, 2.4111e-01, -6.9836e-02, 8.8148e-03),
    4: (-78.741, -9.5298e-03, -3.3281e-02, 1.4627e-01, -4.3594e-01, 7.9869e-01, -9.3897e-01, 6.8546e-01, -2.8121e-01, 4.9333e-02),
    6: (-37.5957, -4.2942e-02, 4.1584e-02, -3.5856e-01, 1.2006e+00, -2.4629e+00, 3.1057e+00, -2.3926e+00, 1.0416e+00, -1.9942e-01),
    7: (-0.7328, 5.0161e-02, -7.3074e-01, 2.264e+00, -4.7266e+00, 6.5004e+00, -5.8042e+00, 3.2194e+00, -1.0013e+00, 1.3192e-01),
    8: (-99.0, 3.637e-02, -5.5734e-01, 1.4999e+00, -2.894e+00, 3.7275e+00, -3.1605e+00, 1.6835e+00, -5.0696e-01, 6.5666e-02),
    9: (-59.132, -4.8753e-02, 3.2337e-03, 2.5463e-02, -1.2171e-01, 1.9305e-01, -1.6985e-01, 8.6888e-02, -2.4173e-02, 2.8692e-03),
    10: (-0.0144, -1.5536e-01, 1.2212e-01, -9.894e-02, 3.0766e-02, 2.7167e-02, -3.2783e-02, 1.45e-02, -3.0929e-03, 2.6381e-04),
    11: (0.0381, -1.3874e-01, 1.2941e-01, -1.3206e-01, 9.1643e-02, -4.2377e-02, 1.3316e-02, -2.747e-03, 3.3217e-04, -1.7652e-05),
    12: (-18.4331, -7.2739e-02, 1.0629e-01, -1.1617e-01, 9.5883e-02, -5.5342e-02, 2.0387e-02, -4.4771e-03, 5.3227e-04, -2.638e-05),
    13: (-0.977, 8.7444e-02, -4.729e-02, 2.3223e-02, -1.0894e-02, 5.8387e-03, -2.0809e-03, 4.0667e-04, -4.0287e-05, 1.5922e-06),
    14: (-1.31, 2.9972e-02, -5.0023e-02, 2.1998e-02, -5.2106e-03, 7.7544e-04, -7.4619e-05, 4.4991e-06, -1.5416e-07, 2.2865e-09),
    15: (-0.9877, -1.0743e-01, 2.9911e-02, -7.071e-03, 1.2149e-03, -1.4127e-04, 1.0608e-05, -4.8524e-07, 1.2104e-08, -1.2377e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12216250B2/embodiment-5")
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
