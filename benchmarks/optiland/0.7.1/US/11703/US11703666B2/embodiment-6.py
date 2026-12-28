"""US11703666B2/embodiment-6: wide-angle lens, 6 elements, 5.33 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.33 / 1.6
HALF_FIELD = 59.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.19, 1.24, (1.8513, 40.1)),  # 1
    (2.996, 3.257, None),
    (-21.075, 4.8, (1.6129, 37.01)),
    (-10.369, 3.025, None),
    (INF, 1.283, None),  # 5: stop
    (15.349, 4.35, (1.592, 67.02)),
    (-9.148, 0.414, None),
    (21.443, 4.69, (1.603, 65.46)),
    (-9.19, 0.15, None),
    (-9.349, 0.7, (1.7618, 26.61)),  # 10
    (7.758, 0.357, None),
    (8.599, 4.27, (1.7292, 54.67)),
    (-68.349, 1.0, None),
    (INF, 0.9, (1.5163, 64.15)),
    (INF, 3.146, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.0375, -4.5404e-03, 1.8782e-04, -4.3223e-06, 4.2152e-08),
    2: (-2.9909, 2.5856e-03, -2.9708e-04, 2.5203e-05, -7.3918e-07),
    6: (0.0, -2.4765e-04, -2.7521e-06, -4.5816e-08, -3.0895e-09),
    7: (0.0, 1.5283e-04, 8.7627e-07, -1.768e-07, 2.5664e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11703666B2/embodiment-6")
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
