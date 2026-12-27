"""US10429616B2/example-1: miniature camera lens, 5 elements, 4 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2.19
HALF_FIELD = 38.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.259, None),  # 1: stop
    (1.51762, 0.58514, (1.544, 55.57)),
    (24.68794, 0.04131, None),
    (10.85217, 0.24137, (1.65, 21.54)),
    (2.79127, 0.38567, None),  # 5
    (60.63899, 0.46745, (1.535, 56.16)),
    (197.1614, 0.3829, None),
    (-6.69444, 0.52088, (1.535, 56.16)),
    (-1.27267, 0.38625, None),
    (-3.11964, 0.59446, (1.535, 56.16)),  # 10
    (1.92354, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.33339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 7.506331e-03, -4.512954e-02, 1.006751e-01, -8.764735e-02, 0.0, 0.0, 0.0),
    3: (0.0, -1.394127e-01, 4.693264e-01, -6.70328e-01, 2.820225e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.625579e-01, 6.236078e-01, -8.557027e-01, 3.765263e-01, 2.557405e-02, 0.0, 0.0),
    5: (-2.14973, -2.462439e-02, 2.62773e-01, -2.428849e-01, 6.983993e-02, 7.024283e-02, 0.0, 0.0),
    6: (0.0, -1.129055e-01, -1.091413e-01, 3.006164e-01, -3.330509e-01, 1.715749e-01, 0.0, 0.0),
    7: (0.0, -7.915829e-02, -1.165505e-01, 1.421465e-01, -1.154202e-01, 4.978464e-02, 0.0, 0.0),
    8: (0.0, 1.670236e-02, 9.83899e-02, -2.770284e-01, 2.824681e-01, -1.673378e-01, 5.173233e-02, -6.121296e-03),
    9: (-5.0, -7.644651e-02, 1.803216e-01, -1.332146e-01, 4.865946e-02, -9.370523e-03, 9.278256e-04, -4.546733e-05),
    10: (0.0, -4.29493e-02, 2.119091e-02, -1.783729e-05, -1.022848e-03, 1.745288e-04, -8.576592e-06, -1.050195e-07),
    11: (-11.78417, -6.811694e-02, 2.594775e-02, -7.49403e-03, 1.262376e-03, -1.222612e-04, 5.279832e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429616B2/example-1")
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
