"""US11385445B2/example-1: wide-angle lens, 5 elements, 6 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.9984, 2.0473, (1.80998, 40.9)),  # 1
    (3.5491, 3.4891, None),
    (-6.1717, 3.2659, (1.68948, 31)),
    (-6.2468, 1.9333, None),
    (INF, 2.024, None),  # 5: stop
    (6.3303, 5.5988, (1.618, 63.4)),
    (-9.7381, 0.6958, None),
    (-6.2704, 0.9386, (1.94595, 18)),
    (-19.504, 0.6784, None),
    (7.5595, 2.7994, (1.55332, 71.7)),  # 10
    (120.2816, 0.0, None),
    (INF, 0.35, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 3.8833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.07482, -2.59349e-03, -6.52845e-05, 3.00582e-06, 2.6497e-07, -1.38263e-08, 1.68143e-10, 4.23332e-13),
    2: (-2.08231, -3.08738e-03, 5.61324e-05, -9.17779e-05, 2.67058e-05, -3.35873e-06, 2.1077e-07, -5.23405e-09),
    3: (3.14225, 4.58808e-04, -3.64809e-05, 1.59276e-05, 2.2451e-06, -3.90622e-07, 4.71993e-08, 5.86261e-10),
    4: (0.729564, 2.23941e-04, -1.68856e-05, 4.94818e-06, -4.16775e-07, 2.92135e-08, 4.43208e-11, -5.92285e-11),
    10: (-1.78103, -6.04861e-04, -7.11562e-06, -1.20568e-06, -1.92762e-07, -9.26805e-09, 2.22427e-09, -7.45804e-11),
    11: (0.0, -1.10839e-03, 2.38457e-05, -2.9379e-06, -2.35991e-08, 8.07284e-09, -3.2219e-10, 1.73955e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11385445B2/example-1")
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
