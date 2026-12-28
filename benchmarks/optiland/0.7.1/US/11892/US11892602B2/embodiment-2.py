"""US11892602B2/embodiment-2: miniature camera lens, 8 elements, 6.484 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.484 / 2.8
HALF_FIELD = 27.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.45, None),  # 1: stop
    (1.669, 0.854, (1.5346, 55.69)),
    (12.532, 0.03, None),
    (6.461, 0.242, (1.6359, 23.82)),
    (4.012, 0.134, None),  # 5
    (13.933, 0.246, (1.6501, 21.44)),
    (11.658, 0.131, None),
    (-7.815, 0.375, (1.6153, 25.94)),
    (-6.116, 0.147, None),
    (-6.867, 0.637, (1.67, 19.39)),  # 10
    (11.501, 0.465, None),
    (6.814, 0.267, (1.5346, 55.69)),
    (3.871, 0.343, None),
    (-16.429, 1.0, (1.6153, 25.94)),
    (-5.747, 0.03, None),  # 15
    (5.949, 0.706, (1.5346, 55.69)),
    (3.147, 0.2, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.737, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0525, 4.5055e-03, 5.2528e-04, 3.1426e-03, -4.9593e-03, 4.675e-03, -3.7823e-03, 1.9529e-03, -5.5851e-04, -2.3472e-05),
    3: (66.903, -2.9698e-02, 2.0575e-01, -5.4155e-01, 8.0358e-01, -7.0329e-01, 3.3208e-01, -4.6422e-02, -2.7208e-02, 1.0167e-02),
    4: (27.304, -6.502e-02, 2.3782e-01, -5.8584e-01, 8.6711e-01, -7.5225e-01, 3.7891e-01, -1.032e-01, 1.1951e-02, -5.7584e-05),
    5: (-68.95, 1.0157e-01, -1.7742e-01, 4.321e-01, -9.6035e-01, 1.6672e+00, -1.8769e+00, 1.2674e+00, -4.6603e-01, 7.2027e-02),
    6: (39.613, -2.4225e-02, 7.2893e-03, -4.2577e-03, 2.4368e-02, -4.6825e-02, 4.3197e-02, -1.078e-02, 0.0, 0.0),
    7: (-98.162, -2.5107e-02, -2.4021e-02, 8.1352e-02, -7.8416e-02, -4.5337e-02, 1.3048e-01, -4.5624e-02, 0.0, 0.0),
    8: (-18.599, -9.7184e-03, -3.4776e-02, 4.1579e-02, -2.7522e-02, -1.3065e-01, 2.0951e-01, -8.8996e-02, 0.0, 0.0),
    9: (5.2854, -1.1527e-02, -2.8278e-02, 1.71e-02, -9.9059e-02, 1.5021e-01, -1.2919e-01, 4.9514e-02, 0.0, 0.0),
    10: (38.659, -9.1693e-02, -1.0768e-02, 6.2741e-03, -1.0307e-01, 2.1976e-01, -2.2563e-01, 9.6067e-02, 0.0, 0.0),
    11: (-35.049, -4.6699e-02, 4.1589e-02, -3.8432e-02, 3.7813e-02, -1.9916e-02, 4.8122e-03, -3.4824e-04, 0.0, 0.0),
    12: (15.126, -1.7934e-01, 1.0264e-01, -3.5482e-02, 1.4902e-02, -2.6475e-02, 3.2318e-02, -1.9761e-02, 5.9495e-03, -7.1993e-04),
    13: (-6.61, -1.5038e-01, 6.0742e-02, -1.5666e-03, -8.5795e-03, 1.4542e-03, 2.8452e-03, -1.9581e-03, 5.0018e-04, -4.7351e-05),
    14: (44.159, 4.0001e-02, -6.4104e-02, 4.2307e-02, -1.2179e-02, -5.9614e-04, 1.6467e-03, -5.5231e-04, 8.4387e-05, -5.1978e-06),
    15: (-46.421, -2.7949e-02, 7.6773e-03, -9.5143e-03, 5.8657e-03, -1.9672e-03, 4.3399e-04, -6.5175e-05, 5.9202e-06, -2.3816e-07),
    16: (-11.571, -1.0906e-01, 3.0056e-02, -6.7765e-03, -1.3967e-03, 1.653e-03, -4.8322e-04, 6.8033e-05, -4.7998e-06, 1.3651e-07),
    17: (-3.6497, -8.7905e-02, 3.6259e-02, -1.3314e-02, 3.7195e-03, -7.721e-04, 1.1482e-04, -1.1483e-05, 6.8242e-07, -1.7946e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11892602B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
