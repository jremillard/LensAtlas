"""US10379320B2/embodiment-1: miniature camera lens, 6 elements, 3.9 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 1.8
HALF_FIELD = 42.005

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.175, None),  # 1: stop
    (2.497, 0.698, (1.544, 56.1)),
    (6.125, 0.054, None),
    (6.141, 0.54, (1.7093, 40.55)),
    (-259.398, 0.09, None),  # 5
    (-5.488, 0.223, (1.615, 25.3)),
    (-2.368, 0.083, None),
    (-1.664, 0.244, (1.7375, 22.04)),
    (-7.536, 0.117, None),
    (4.937, 0.869, (1.544, 56.2)),  # 10
    (-1.931, 0.842, None),
    (-2.917, 0.538, (1.526, 53.1)),
    (3.021, 0.439, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.306, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0207, -1.646056e-02, -1.2674726e-02, -9.80726e-04, -2.0240384e-02, 2.9245074e-02, -1.7575019e-02, 2.552021e-03),
    3: (18.122, -1.991009e-01, 7.1158834e-02, -2.5570349e-02, 1.1611201e-02, -1.286049e-03, -2.439e-03, -7.2197e-04),
    4: (18.965, -1.8427337e-01, 3.8569179e-02, 1.7161171e-02, -2.0645403e-02, 1.1871868e-02, -1.0467822e-02, 2.087435e-03),
    5: (34865.0, -9.7026227e-02, -1.6840204e-01, 1.6605816e-01, -5.1821021e-02, 3.396314e-03, -7.60821e-04, 3.70609e-04),
    6: (8.7323, -5.3955204e-02, -1.7498629e-01, 1.3478959e-01, 3.565576e-03, -9.592001e-03, -3.233075e-03, 1.095277e-03),
    7: (-2.363, -2.1791866e-02, -7.7556678e-02, 8.5866327e-02, -1.7559995e-02, 2.620254e-03, -2.114653e-03, 3.63072e-04),
    8: (-0.21323, -1.3031292e-02, 5.7244231e-02, 2.8164492e-02, -1.3322967e-02, -5.239532e-03, 2.42e-03, -1.18e-05),
    9: (-46.385, -6.9280584e-02, 8.4599384e-02, -1.6241363e-02, -6.35226e-04, 9.77303e-04, -1.69e-04, -1.48e-05),
    10: (8.3849, -5.616846e-02, 1.9342024e-02, -2.2751754e-02, 6.827053e-03, -9.51e-04, -1.96e-05, 8.13e-05),
    11: (-0.061732, 1.0130296e-01, -3.1642931e-02, 2.25449e-03, -8.12e-05, -2.67e-04, 8.01e-05, 2.68e-05),
    12: (-0.028668, 3.1607571e-02, -5.3405184e-02, 2.3930005e-02, -7.371467e-03, 9.55773e-04, 1.53e-04, -3.76e-05),
    13: (-0.77922, -4.8808515e-02, 6.628397e-03, -4.25119e-04, -4.4e-05, 1.12e-05, -8.18e-07, 1.88e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379320B2/embodiment-1")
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
