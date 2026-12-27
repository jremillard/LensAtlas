"""US9207432B2/example-4: miniature camera lens, 5 elements, 3.981 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.981 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.2048, 0.515, (1.544, 55.9)),  # 1
    (20.00397, 0.029, None),
    (INF, 0.061, None),  # 3: stop
    (-17.86002, 0.25, (1.632, 23.4)),
    (3.32476, 0.325, None),  # 5
    (-4.99496, 0.3, (1.632, 23.4)),
    (-4.24492, 0.58, None),
    (-2.17568, 0.34, (1.544, 55.9)),
    (-1.21147, 0.25, None),
    (-10.09346, 0.594, (1.544, 55.9)),  # 10
    (1.63382, 0.3, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.9879454, 2.8123464e-01, -1.7250678e-01, 4.3343214e-01, -8.8304434e-01, 1.0963824e+00, -5.5194381e-01),
    2: (-21.0, 3.0173843e-02, -6.3408481e-02, 1.9368589e-01, -2.8772252e-01, 6.5743947e-02, 8.4596523e-02),
    4: (8.9169807, 8.8527938e-02, -1.1055826e-01, 5.6406006e-01, -1.8857657e+00, 3.0171977e+00, -1.7312885e+00),
    5: (9.000009, 3.9010611e-02, 4.3246178e-01, -1.9985378e+00, 5.5961516e+00, -8.4253587e+00, 5.9183141e+00),
    6: (9.0, -1.087011e-01, -2.3259002e-01, 3.9556537e-01, -8.1733574e-01, 7.1401496e-01, -2.4860946e-01),
    7: (7.5305416, -3.0962616e-02, -1.5311983e-01, 3.060719e-01, -4.9459461e-01, 4.621798e-01, -8.9160029e-02),
    8: (1.4188533, 3.9554427e-02, 4.2027757e-01, -7.8090848e-01, 6.0490957e-01, -2.4616608e-01, 4.4979662e-02),
    9: (-6.0472742, -2.0224009e-01, 6.4140505e-01, -7.3710927e-01, 4.0458392e-01, -1.083429e-01, 1.1314658e-02),
    10: (-21.000007, -1.004043e-01, 2.5076903e-02, 1.0169804e-02, -5.5947636e-03, 9.3761572e-04, -5.5277131e-05),
    11: (-11.232233, -7.4387761e-02, 1.6854525e-02, -3.7411057e-03, 4.9755084e-04, -4.3585879e-05, 2.7995917e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9207432B2/example-4")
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
