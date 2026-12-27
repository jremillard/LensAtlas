"""US9207432B2/example-2: miniature camera lens, 5 elements, 4.017 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.017 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.22514, 0.662, (1.544, 55.9)),  # 1
    (31.25884, 0.02, None),
    (INF, 0.042, None),  # 3: stop
    (-15.62502, 0.25, (1.632, 23.4)),
    (3.12699, 0.28, None),  # 5
    (-9.99926, 0.3, (1.632, 23.4)),
    (-6.99542, 0.58, None),
    (-2.06145, 0.423, (1.544, 55.9)),
    (-1.1542, 0.25, None),
    (-6.93092, 0.526, (1.544, 55.9)),  # 10
    (1.80495, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.2425414, 2.8123464e-01, -1.8402663e-01, 2.6310035e-01, -3.0980938e-01, 2.9838432e-01, -1.4641405e-01),
    2: (-20.999991, 3.0173843e-02, -5.6907025e-02, 3.3416586e-01, -7.2243427e-01, 4.8766661e-01, -3.1787555e-02),
    4: (-20.999999, 8.8527938e-02, 8.8532019e-02, -3.0132871e-01, 5.7766007e-01, -7.8639365e-01, 5.8313067e-01),
    5: (9.000009, 3.9010611e-02, 5.6149643e-01, -2.7219392e+00, 7.7385197e+00, -1.1525123e+01, 7.5326775e+00),
    6: (-20.9863, -1.087011e-01, -2.4386153e-01, 5.8549849e-01, -2.0537737e+00, 3.8132723e+00, -3.1323672e+00),
    7: (8.9999996, -3.0962616e-02, -2.4417848e-01, 4.8493693e-01, -6.4146476e-01, 4.3420354e-01, -8.175923e-02),
    8: (1.599395, 3.9554427e-02, 8.5040992e-02, -6.1776262e-01, 8.7835709e-01, -5.4496566e-01, 1.3571558e-01),
    9: (-5.9777649, -2.0224009e-01, 3.3013704e-01, -5.1474686e-01, 4.1524864e-01, -1.5402933e-01, 2.1279338e-02),
    10: (-21.000009, -1.004043e-01, 3.1256464e-02, 4.4682077e-03, -3.6222591e-03, 6.3839177e-04, -3.8115222e-05),
    11: (-16.617535, -7.4387761e-02, 2.2728331e-02, -6.206022e-03, 7.8740951e-04, -3.0066998e-05, -1.7660801e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9207432B2/example-2")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
