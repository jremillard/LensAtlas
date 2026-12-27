"""US9170403B2/example-2: miniature camera lens, 5 elements, 3.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.42005, 0.378, (1.53391, 55.89)),  # 1
    (2.65138, 0.06, None),
    (INF, 0.201, None),  # 3: stop
    (5.04958, 0.3, (1.63351, 23.63)),
    (2.55278, 0.1, None),  # 5
    (3.41599, 0.538, (1.53391, 55.89)),
    (-16.96972, 0.283, None),
    (5.02639, 0.347, (1.54488, 54.87)),
    (-4.53903, 0.47, None),
    (6.01218, 0.542, (1.53391, 55.89)),  # 10
    (1.15918, 0.6, None),
    (INF, 0.092, (1.51633, 64.14)),
    (INF, 0.117, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (0.03688, 1.13346e-02, -1.74264e-02, -5.43141e-01, 2.63453e+00, -5.36357e+00, 4.77618e+00, -1.07701e+00, -5.97604e-01),
    2: (5.76779, 1.22454e-02, -1.64688e-01, 1.03526e-01, -4.09774e-01, 8.19402e-01, -1.09928e+00, 5.99782e-01, -2.25159e-01),
    4: (1.63265, 9.29142e-02, -1.28469e+00, 5.44632e+00, -1.64301e+01, 2.89953e+01, -2.89619e+01, 1.42087e+01, -2.20041e+00),
    5: (-18.4632, 1.31741e-01, -1.32243e+00, 5.13173e+00, -1.25929e+01, 1.88854e+01, -1.72811e+01, 9.0429e+00, -2.03372e+00),
    6: (-7.3589, -3.14869e-02, 7.65602e-02, -1.18064e+00, 4.42384e+00, -8.2173e+00, 8.11868e+00, -3.90809e+00, 6.76344e-01),
    7: (48.0319, -1.06906e-01, 6.15188e-01, -3.34843e+00, 8.09585e+00, -1.12854e+01, 9.21241e+00, -4.10335e+00, 7.90095e-01),
    8: (5.30453, 2.88455e-02, -4.01473e-01, 7.54143e-01, -1.40261e+00, 1.58676e+00, -1.05877e+00, 3.30224e-01, -2.17334e-02),
    9: (-5.05442, -1.25295e-02, -6.24693e-02, -2.07484e-01, 1.02927e+00, -1.85272e+00, 1.68075e+00, -7.29581e-01, 1.18177e-01),
    10: (-12.3106, 7.00101e-02, -8.22827e-01, 6.29501e-01, -1.40765e-02, -1.47729e-01, 8.55657e-02, -2.94186e-02, 4.63354e-03),
    11: (-5.85157, 8.37355e-02, -4.73144e-01, 4.87833e-01, -1.91488e-01, -7.40403e-03, 3.1318e-02, -9.84398e-03, 1.0279e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170403B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
