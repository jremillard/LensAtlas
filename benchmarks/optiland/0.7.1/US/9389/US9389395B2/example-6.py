"""US9389395B2/example-6: miniature camera lens, 4 elements, 2.69 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.69 / 2.3
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (1.654, 0.687, (1.5438, 55.57)),
    (-3.474, 0.016, None),
    (7.265, 0.19, (1.6349, 23.97)),
    (1.798, 0.449, None),  # 5
    (-2.705, 0.743, (1.5348, 55.66)),
    (-0.659, 0.016, None),
    (2.214, 0.384, (1.5348, 55.66)),
    (0.553, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.652, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.756e-02, -2.12e-02, -1.478e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.587e-01, -5.257e-02, 5.446e-01, -5.691e-01, 0.0, 0.0, 0.0),
    4: (0.0, -2.207e-01, -4.325e-02, 9.343e-01, -7.138e-01, 0.0, 0.0, 0.0),
    5: (0.0, -5.637e-02, -8.342e-02, 4.008e-01, -1.919e-01, 0.0, 0.0, 0.0),
    6: (0.0, 1.287e-01, -3.77e-01, 5.127e-01, -2.442e-01, 0.0, 0.0, 0.0),
    7: (-4.39, -2.762e-01, 2.888e-01, -3.85e-01, 4.029e-01, -1.363e-01, 0.0, 0.0),
    8: (0.0, -4.111e-01, 1.268e-01, 8.174e-02, -7.91e-02, 2.482e-02, -2.983e-03, 4.761e-05),
    9: (-4.537, -1.893e-01, 1.134e-01, -5.001e-02, 1.392e-02, -2.08e-03, 6.238e-05, 1.332e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9389395B2/example-6")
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
