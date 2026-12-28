"""US8976464B2/example-2: miniature camera lens, 4 elements, 2.21 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.21 / 2.19
HALF_FIELD = 33.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.483, 0.49, (1.5346, 56.16)),
    (-1.8, 0.09, None),
    (-2.471, 0.245, (1.6355, 23.91)),
    (5.0, 0.271, None),  # 5
    (-1.054, 0.46, (1.5346, 56.16)),
    (-0.573, 0.027, None),
    (1.203, 0.363, (1.5346, 56.16)),
    (0.533, 0.25, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.594, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.632e-02, -2.367e-01, -3.804e-02, -1.922e+00, 2.162e+00, 0.0, 0.0),
    3: (0.0, 6.521e-01, -4.266e+00, 9.279e+00, -7.375e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.297e+00, -8.803e+00, 2.153e+01, -1.696e+01, -2.775e-01, 0.0, 0.0),
    5: (0.0, 1.217e+00, -6.169e+00, 1.287e+01, -1.302e+01, 6.02e+00, 0.0, 0.0),
    6: (0.0, 1.645e+00, -2.527e+00, 2.231e+00, -2.183e+00, 2.579e+00, 0.0, 0.0),
    7: (-4.387, -4.573e-01, 2.43e+00, -4.456e+00, 4.219e+00, -1.003e+00, -2.34e-01, 0.0),
    8: (0.0, -8.876e-01, 1.222e+00, -1.654e+00, 1.17e+00, -3.217e-01, 0.0, 0.0),
    9: (-5.516, -3.642e-01, 4.722e-01, -5.1e-01, 2.35e-01, 2.483e-02, -6.523e-02, 1.786e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976464B2/example-2")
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
