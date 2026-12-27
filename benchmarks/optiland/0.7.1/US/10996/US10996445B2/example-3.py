"""US10996445B2/example-3: camera lens, 12 elements, 34.993 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 34.993 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.84269, 2.4, (1.60311, 60.64)),  # 1
    (24.6343, 6.08, None),
    (57.99304, 2.4, (1.497, 81.54)),
    (25.51564, 2.5, None),
    (50.41088, 4.38, (1.7725, 49.5)),  # 5
    (100.97491, 6.8, None),
    (34.34135, 6.75, (1.62004, 36.26)),
    (245.59532, 4.88, None),
    (-562.71389, 3.16, (1.83918, 23.86)),
    (26.98954, 5.4, (1.911, 35.22)),  # 10
    (-87.05847, 4.74, None),
    (INF, 9.3, None),  # 12: stop
    (-17.63481, 2.41, (1.5801, 39.99)),
    (145.72513, 6.0, (1.6124, 60.68)),
    (-23.19562, 0.3, None),  # 15
    (141.55364, 8.5, (1.59743, 61.25)),
    (-39.47489, 1.89, None),
    (-67.07551, 3.03, (1.497, 81.54)),
    (-40.2395, 4.41, (1.51601, 77.54)),
    (-31.20465, 4.5, None),  # 20
    (-25.56246, 3.3, (1.88835, 35.81)),
    (-47.20706, 25.635, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    5: (0.0, 1.5532851e-05, 3.7709937e-07, -1.6468475e-08, 5.404637e-10, 3.4215026e-11, -1.2682966e-12, -7.8015884e-14, 6.0538338e-15, -4.0280349e-16, 1.4030175e-17, 3.4734365e-19, 3.2264423e-20, 4.1773837e-21, -1.4213676e-22, -7.6111867e-24, -5.1414474e-25, 4.8239498e-26),
    6: (0.0, 1.0901524e-05, 6.9473961e-07, -3.7465592e-08, 8.7081108e-10, -2.1697174e-11, 1.0152644e-12, -1.5159066e-13, 5.5855065e-15, 2.5447934e-16, 1.2722712e-17, -8.2729445e-19, 6.2759357e-20, -7.8801371e-21, 6.1842121e-22, 1.459639e-23, -2.301919e-24, 6.0854924e-26),
    16: (0.0, 3.4285205e-06, -1.8227487e-07, 8.4872401e-09, 3.9049988e-09, -1.4518178e-10, -7.6786768e-12, 1.0084892e-12, 8.5450534e-15, -1.2689952e-15, -6.2636154e-17, -3.0759692e-18, 9.8269663e-20, 1.106209e-20, 1.4913222e-23, -2.9724289e-24, 3.1696942e-25, -3.2929111e-26),
    17: (0.0, 1.6399576e-05, -1.5155513e-06, 1.9009201e-07, -7.6974405e-09, -3.1227443e-10, 5.9389439e-11, -1.2468e-12, -8.9382169e-14, 3.0529931e-15, -2.1546153e-17, 9.3338545e-18, 1.1084839e-20, -1.1347597e-20, -6.4362752e-22, 9.1032485e-25, -2.9576309e-24, 1.8498003e-25),
    21: (0.0, -8.0665889e-06, 0.0, -7.1170622e-09, 0.0, -1.1325883e-11, 0.0, 8.0257666e-14, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    22: (0.0, -1.0155214e-05, 0.0, -7.790914e-09, 0.0, 1.0274282e-11, 0.0, -2.9389999e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10996445B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
