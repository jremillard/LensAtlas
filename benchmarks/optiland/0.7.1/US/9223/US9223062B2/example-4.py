"""US9223062B2/example-4: miniature camera lens, 4 elements, 2.88 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.04
HALF_FIELD = 38.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.486, 0.638, (1.5438, 55.57)),
    (-4.093, 0.03, None),
    (-8.068, 0.3, (1.6142, 25.58)),
    (3.033, 0.466, None),  # 5
    (-3.469, 0.855, (1.5346, 56.16)),
    (-0.682, 0.03, None),
    (3.449, 0.4, (1.5346, 56.16)),
    (0.578, 0.4, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.473, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.329, -6.962e-02, -3.346e-02, -1.967e-01, 2.914e-01, -4.165e-01, 0.0, 0.0),
    3: (0.0, 5.222e-01, -2.66e+00, 5.862e+00, -6.693e+00, 2.917e+00, 0.0, 0.0),
    4: (0.0, 5.915e-01, -2.725e+00, 5.931e+00, -6.563e+00, 2.915e+00, 0.0, 0.0),
    5: (-0.05936, 2.378e-01, -5.256e-01, 8.844e-01, -6.433e-01, 2.135e-01, 0.0, 0.0),
    6: (-0.1915, 1.235e-01, -3.734e-01, 6.56e-01, -1.199e+00, 1.638e+00, -1.245e+00, 4.009e-01),
    7: (-4.52, -1.68e-01, 4.095e-02, 1.803e-02, 2.599e-03, -5.981e-02, 7.548e-02, -2.392e-02),
    8: (0.0, -3.32e-01, 1.137e-01, 7.181e-03, -5.164e-03, -2.816e-03, 1.368e-03, -1.587e-04),
    9: (-4.9, -1.701e-01, 1.068e-01, -5.209e-02, 1.665e-02, -3.22e-03, 3.138e-04, -9.704e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223062B2/example-4")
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
