"""US11543631B2/embodiment-3: wide-angle lens, 5 elements, 1.925 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.925 / 2.05
HALF_FIELD = 48.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.569, None),  # 1: stop
    (3.408, 0.326, (1.6359, 23.82)),
    (3.047, 0.23, None),
    (4.825, 0.581, (1.545, 55.81)),
    (-3.3, 0.082, None),  # 5
    (2177.491, 0.304, (1.661, 20.53)),
    (3.575, 0.1, None),
    (-4.575, 0.896, (1.545, 55.81)),
    (-0.764, 0.04, None),
    (1.429, 0.563, (1.6153, 25.94)),  # 10
    (0.694, 0.49, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-30.928, 3.3366e-01, 1.5886e-01, -2.9833e+00, 1.7657e+01, -5.7544e+01, 1.1366e+02, -1.3478e+02, 8.8203e+01, -2.4656e+01),
    3: (-27.169, 8.3854e-01, -5.2058e+00, 7.8654e+01, -7.5247e+02, 4.6145e+03, -1.7891e+04, 4.2437e+04, -5.6218e+04, 3.1787e+04),
    4: (65.175, 6.7478e-02, -8.8803e-01, 2.0752e+01, -5.3656e+02, 7.6807e+03, -6.3927e+04, 3.0606e+05, -7.8406e+05, 8.326e+05),
    5: (7.2805, -1.0773e+00, 3.215e+00, -9.0955e+00, -1.0964e+01, 1.5016e+02, -6.3359e+02, 1.8021e+03, -3.0425e+03, 2.1294e+03),
    6: (99.0, -1.7728e+00, 8.5483e+00, -7.691e+01, 5.5793e+02, -2.7194e+03, 8.1801e+03, -1.4402e+04, 1.3499e+04, -5.1307e+03),
    7: (2.0326, -7.4097e-01, 1.3197e+00, 1.5459e-01, -8.7191e+00, 2.7359e+01, -5.8431e+01, 8.4883e+01, -6.906e+01, 2.3024e+01),
    8: (-1.0927, 2.0263e-01, -1.618e+00, 9.4483e+00, -2.9039e+01, 5.3066e+01, -6.1535e+01, 4.2698e+01, -1.4433e+01, 1.0926e+00),
    9: (-0.93892, -2.2111e-01, 2.95e+00, -1.3401e+01, 3.651e+01, -6.4278e+01, 7.3831e+01, -5.3114e+01, 2.1565e+01, -3.7421e+00),
    10: (-34.14, 2.7253e-01, -1.0934e+00, 2.0608e+00, -2.7763e+00, 2.6121e+00, -1.6367e+00, 6.3351e-01, -1.3404e-01, 1.1672e-02),
    11: (-4.2871, -1.1962e-01, 8.7831e-02, -1.0361e-01, 9.5673e-02, -5.6839e-02, 2.0831e-02, -4.5612e-03, 5.4606e-04, -2.7353e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11543631B2/embodiment-3")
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
