"""US9110271B2/example-5: miniature camera lens, 7 elements, 6.878 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.878 / 2.4
HALF_FIELD = 40.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (4.675, 0.859, (1.5438, 55.57)),
    (-8.414, 0.062, None),
    (-200.0, 0.45, (1.6349, 23.97)),
    (7.659, 0.786, None),  # 5
    (-21.168, 0.691, (1.5438, 55.57)),
    (-7.732, 0.05, None),
    (21.372, 0.6, (1.6349, 23.97)),
    (9.658, 0.49, None),
    (-3.936, 1.255, (1.5346, 56.16)),  # 10
    (-1.916, 0.053, None),
    (10.446, 0.7, (1.6349, 23.97)),
    (4.872, 0.62, None),
    (5.8439, 1.076, (1.5346, 56.16)),
    (2.3606, 0.8, None),  # 15
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.825, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.432e-03, -2.089e-03, 7.323e-04, -3.283e-04, 0.0, 0.0, 0.0),
    3: (0.0, 4.564e-03, -2.681e-04, -1.27e-03, -5.908e-05, 0.0, 0.0, 0.0),
    4: (0.0, -8.319e-03, 5.956e-03, -2.557e-03, 1.074e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.155e-02, 5.035e-03, -1.393e-03, 1.608e-05, 0.0, 0.0, 0.0),
    6: (0.0, -7.998e-03, -2.37e-03, 6.397e-05, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.52e-03, -2.179e-03, -1.145e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.669e-02, 3.46e-04, -3.424e-04, 1.356e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.691e-02, 9.317e-04, -1.628e-04, 2.288e-05, 0.0, 0.0, 0.0),
    10: (0.0, 1.727e-03, 1.965e-03, -4.42e-05, -8.083e-06, 0.0, 0.0, 0.0),
    11: (-2.666, -1.334e-02, 1.895e-03, 1.214e-04, -1.279e-05, -7.944e-07, 7.298e-08, 0.0),
    12: (0.0, -3.078e-04, -5.628e-04, 1.934e-05, -2.787e-06, 1.451e-07, 0.0, 0.0),
    13: (0.0, -6.574e-03, -9.109e-05, 5.202e-06, -2.477e-07, 2.263e-08, -7.679e-10, 0.0),
    14: (0.0, -1.543e-02, 5.717e-04, 7.067e-06, -9.246e-07, 1.347e-08, 2.033e-10, -4.363e-12),
    15: (-4.955, -8.384e-03, 4.834e-04, -2.101e-05, 4.973e-07, -7.305e-09, 8.752e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110271B2/example-5")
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
