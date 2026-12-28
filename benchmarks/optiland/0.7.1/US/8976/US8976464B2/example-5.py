"""US8976464B2/example-5: miniature camera lens, 4 elements, 1.76 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.76 / 2.2
HALF_FIELD = 35.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.035, None),  # 1: stop
    (1.27, 0.384, (1.5346, 56.16)),
    (-1.232, 0.02, None),
    (-5.534, 0.2, (1.6355, 23.91)),
    (1.729, 0.245, None),  # 5
    (-1.137, 0.412, (1.5346, 56.16)),
    (-0.502, 0.02, None),
    (1.341, 0.333, (1.5346, 56.16)),
    (0.455, 0.2, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4541, -3.084e-01, -7.05e-01, -1.609e+00, -2.963e+01, 0.0, 0.0, 0.0),
    3: (4.591, 7.617e-01, -1.061e+01, 5.039e+01, -1.09e+02, 1.444e+02, 0.0, 0.0),
    4: (17.97, 5.023e-01, -8.662e+00, 7.578e+00, 1.558e+02, -3.645e+02, 0.0, 0.0),
    5: (4.667, 3.349e-01, -2.397e+00, -1.151e+01, 7.875e+01, -1.199e+02, 0.0, 0.0),
    6: (-0.7661, 1.142e+00, -8.712e-01, -3.114e+00, 0.0, 0.0, 0.0, 0.0),
    7: (-0.8945, 1.679e+00, -5.138e+00, 1.819e+01, -3.585e+01, 2.639e+01, 0.0, 0.0),
    8: (1.646, -1.785e+00, 3.772e+00, -8.154e+00, 7.245e+00, 3.028e+00, -1.057e+01, 2.789e+00),
    9: (-4.904, -7.319e-01, 1.488e+00, -2.646e+00, 2.945e+00, -1.926e+00, 6.179e-01, -6.409e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976464B2/example-5")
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
