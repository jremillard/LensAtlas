"""US9507125B2/example-9: miniature camera lens, 7 elements, 7.47 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.47 / 2.6
HALF_FIELD = 38.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.789, 0.46, (1.5438, 55.57)),  # 1
    (16.752, 0.16, None),
    (INF, 0.11, None),  # 3: stop
    (95.0, 0.52, (1.5438, 55.57)),
    (-7.479, 0.018, None),  # 5
    (5.133, 0.5, (1.6349, 23.97)),
    (2.77, 0.451, None),
    (26.898, 0.725, (1.5438, 55.57)),
    (-5.144, 0.783, None),
    (-2.2, 1.444, (1.5438, 55.57)),  # 10
    (-2.832, 0.02, None),
    (4.504, 1.293, (1.5438, 55.57)),
    (4.2233, 1.299, None),
    (-11.9795, 0.927, (1.6142, 25.58)),
    (13.4543, 0.25, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.687, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.273e-03, -2.605e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -9.963e-03, -2.187e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 5.816e-03, -8.235e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 3.443e-03, -2.066e-03, -1.004e-03, 3.321e-04, 0.0, 0.0, 0.0),
    6: (-27.83, -1.061e-02, -2.861e-04, -8.302e-05, 1.942e-04, 0.0, 0.0, 0.0),
    7: (-7.256, -3.471e-03, 8.096e-04, 2.716e-04, -1.35e-04, 2.58e-05, 0.0, 0.0),
    8: (0.0, -5.906e-03, 1.742e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -9.927e-04, 1.172e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 2.847e-02, -1.587e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-0.9979, -1.491e-03, 3.939e-04, -2.078e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -2.009e-02, 8.868e-04, -1.527e-04, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.31e-02, 2.096e-04, -1.462e-05, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -8.896e-03, 3.261e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -9.55e-03, 2.211e-04, 4.801e-06, -1.574e-07, -2.691e-09, 9.923e-11, -1.248e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507125B2/example-9")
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
