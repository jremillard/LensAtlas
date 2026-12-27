"""US9507125B2/example-8: miniature camera lens, 7 elements, 7.35 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.35 / 2.5
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.126, 0.488, (1.5438, 55.57)),  # 1
    (27.823, 0.176, None),
    (INF, 0.128, None),  # 3: stop
    (-9.107, 0.504, (1.5438, 55.57)),
    (-5.481, 0.018, None),  # 5
    (4.477, 0.377, (1.6349, 23.97)),
    (2.596, 0.255, None),
    (5.706, 0.494, (1.5438, 55.57)),
    (95.0, 1.192, None),
    (-2.34, 1.176, (1.5438, 55.57)),  # 10
    (-2.194, 0.018, None),
    (6.759, 1.6, (1.5438, 55.57)),
    (4.7209, 1.036, None),
    (-7.3276, 0.926, (1.6142, 25.58)),
    (69.3383, 0.3, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.639, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.517e-03, -2.536e-03, -3.671e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -9.012e-03, 1.39e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.127e-02, 1.686e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 4.298e-03, -1.531e-03, -1.432e-03, 3.826e-04, 0.0, 0.0, 0.0),
    6: (-26.32, -1.117e-02, -6.914e-04, -3.742e-05, 1.584e-04, 0.0, 0.0, 0.0),
    7: (-7.472, -3.998e-03, 1.248e-03, 3.045e-04, -1.142e-04, 2.381e-05, -7.263e-07, 0.0),
    8: (0.0, -3.26e-03, 7.717e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 5.63e-03, 5.377e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.646e-02, -2.033e-03, 4.884e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.7896, -2.76e-03, 4.905e-04, -1.012e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.839e-02, 9.492e-04, -8.811e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.264e-02, 5.286e-04, -2.519e-05, 2.486e-07, 0.0, 0.0, 0.0),
    14: (0.0, 4.685e-04, -1.829e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -5.386e-03, 1.687e-04, -2.906e-07, -9.285e-09, -1.847e-09, 1.26e-12, 2.94e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507125B2/example-8")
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
