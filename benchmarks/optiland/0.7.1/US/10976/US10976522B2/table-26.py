"""US10976522B2/table-26: wide-angle lens, 6 elements, 11.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 11.7 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.02, 7.972, (1.55332, 71.7)),  # 1
    (6.905, 1.357, None),
    (44.634, 2.206, (1.82115, 24.1)),
    (11.929, 5.38, None),
    (INF, 0.187, None),  # 5: stop
    (5.89, 1.169, (1.55332, 71.7)),
    (8.86, 0.1, None),
    (6.835, 1.806, (1.55032, 75.5)),
    (-6.811, 0.7, (2.001, 29.1)),
    (-126.059, 0.1, None),  # 10
    (5.549, 3.072, (1.55332, 71.7)),
    (-7.842, 2.055, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -8.41842e-04, 5.97786e-05, 0.0, 3.44054e-06, 0.0, -1.20121e-06, 0.0, 5.22291e-08, 0.0, -9.74409e-10, 0.0, 7.80981e-12, 0.0, -1.50121e-14, 0.0, -6.81051e-17),
    2: (-1.0, -5.90871e-03, 3.02829e-03, 0.0, -3.92494e-04, 0.0, 1.68137e-05, 0.0, 1.41112e-06, 0.0, -1.21048e-07, 0.0, 2.37607e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 8.06947e-03, 0.0, -1.03001e-03, 0.0, 7.98873e-05, 0.0, -3.21216e-06, 0.0, 5.0907e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 1.00735e-02, 0.0, -2.14946e-03, 0.0, 2.10438e-04, 0.0, -1.05751e-05, 0.0, 2.15786e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -4.32775e-03, 0.0, 8.95263e-03, 0.0, -1.30761e-02, 0.0, 9.06162e-03, 0.0, -2.53424e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 1.51607e-04, 0.0, -6.0279e-04, 0.0, 1.38593e-03, 0.0, -6.23318e-04, 0.0, 6.59382e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -2.27262e-03, 0.0, -1.56308e-04, 0.0, 8.3614e-05, 0.0, -6.18875e-06, 0.0, 1.32104e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -2.26415e-02, 0.0, 5.66259e-03, 0.0, -8.7546e-04, 0.0, 7.77524e-05, 0.0, -2.62727e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-26")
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
