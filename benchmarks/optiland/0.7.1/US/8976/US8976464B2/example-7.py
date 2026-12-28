"""US8976464B2/example-7: miniature camera lens, 4 elements, 1.54 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.54 / 2.22
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (1.387, 0.407, (1.5438, 55.57)),
    (-1.203, 0.131, None),
    (-0.877, 0.203, (1.6142, 25.58)),
    (200.0, 0.09, None),  # 5
    (-1.364, 0.351, (1.5438, 55.57)),
    (-0.484, 0.023, None),
    (0.955, 0.325, (1.5438, 55.57)),
    (0.465, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.262e-01, -8.6e+00, 4.918e+01, -2.104e+02, -2.629e+02, 0.0, 0.0),
    3: (0.0, -1.959e+00, -8.374e-02, 1.161e+01, -4.898e+01, 0.0, 0.0, 0.0),
    4: (0.0, -4.535e+00, 1.501e+01, 3.159e+01, -1.953e+02, 2.779e+02, 0.0, 0.0),
    5: (0.0, -1.219e+00, -1.472e+00, 2.275e+01, -5.917e+01, 4.425e+01, 0.0, 0.0),
    6: (0.0, 2.988e+00, -1.407e+01, 2.802e+01, -6.535e+00, -4.541e+01, 0.0, 0.0),
    7: (-3.319, -2.657e-01, 5.42e+00, -2.116e+01, 3.455e+01, 3.289e+01, -1.723e+02, 1.508e+02),
    8: (0.0, -1.118e+00, -1.716e-01, 2.545e+00, -3.32e+00, -1.236e+00, 5.651e+00, -3.487e+00),
    9: (-4.643, -5.533e-01, 8.722e-01, -1.345e+00, 1.532e+00, -1.215e+00, 5.699e-01, -1.171e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976464B2/example-7")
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
