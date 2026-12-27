"""US11796768B2/embodiment-1: wide-angle lens, 5 elements, 1.872 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.872 / 2.22
HALF_FIELD = 59.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.811, None),  # 1: stop
    (6.782, 0.486, (1.5661, 37.71)),
    (1.376, 0.332, None),
    (2.53, 0.81, (1.5444, 55.82)),
    (-3.483, 0.077, None),  # 5
    (1.683, 0.23, (1.6153, 25.94)),
    (2.448, 0.065, None),
    (-14.707, 1.053, (1.5444, 55.82)),
    (-0.907, 0.03, None),
    (2.199, 0.539, (1.67, 19.39)),  # 10
    (0.786, 0.574, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-197.85, 3.6274e-01, -5.9038e-01, 1.9759e+00, -5.4146e+00, 1.0102e+01, -1.2087e+01, 8.8626e+00, -3.6102e+00, 6.2039e-01),
    3: (-67.795, 2.9791e+00, -1.5938e+01, 7.2221e+01, -1.0009e+02, -4.1326e+02, 1.6244e+03, -3.2507e+02, -4.3221e+03, 3.2521e+03),
    4: (-132.76, 5.8257e-01, 7.0531e+00, -1.8278e+02, 1.7428e+03, -7.2817e+03, 9.5744e+02, 1.0536e+05, -3.5784e+05, 3.8354e+05),
    5: (-0.46014, -1.045e+00, -2.2668e-01, 1.8991e+01, -1.2413e+02, 4.4833e+02, -1.04e+03, 1.5828e+03, -1.4523e+03, 6.0103e+02),
    6: (-14.304, -8.2657e-01, 4.4575e-01, 3.8736e-01, -6.3198e+00, 2.1341e+01, -3.5327e+01, 2.0406e+01, 2.3301e+01, -3.1107e+01),
    7: (0.51026, -6.6413e-02, -1.8169e+00, 6.1322e+00, -1.2792e+01, 1.9135e+01, -1.9527e+01, 1.2636e+01, -4.6301e+00, 7.171e-01),
    8: (140.63, 3.3727e-01, -1.3719e+00, 3.0072e+00, -3.9183e+00, 3.5722e+00, -2.3464e+00, 9.2463e-01, -9.4761e-02, -4.0501e-02),
    9: (-0.64905, 2.4039e-01, -5.6956e-01, 9.5475e-01, -7.2389e-01, 5.6851e-02, 2.8526e-01, -1.751e-01, 4.6632e-02, -7.2879e-03),
    10: (-22.574, -1.1825e-01, -9.0722e-01, 1.7775e+00, -1.7472e+00, 9.6613e-01, -3.6213e-01, 1.0747e-01, -1.3418e-02, -1.771e-03),
    11: (-2.7504, -4.3558e-01, 4.2701e-01, -2.8828e-01, 1.3307e-01, -4.1861e-02, 8.5758e-03, -1.0393e-03, 5.9305e-05, -5.2744e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11796768B2/embodiment-1")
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
