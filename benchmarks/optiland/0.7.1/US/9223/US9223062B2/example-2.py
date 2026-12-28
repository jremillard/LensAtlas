"""US9223062B2/example-2: miniature camera lens, 4 elements, 2.89 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 2.25
HALF_FIELD = 38.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.343, 0.5, (1.5438, 55.57)),
    (-5.487, 0.03, None),
    (-16.761, 0.3, (1.6142, 25.58)),
    (2.528, 0.555, None),  # 5
    (-3.76, 0.609, (1.5346, 56.16)),
    (-0.821, 0.052, None),
    (4.558, 0.422, (1.5346, 56.16)),
    (0.739, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.626, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1887, -4.009e-02, 3.393e-02, -7.032e-01, 1.333e+00, -1.114e+00, 0.0, 0.0),
    3: (0.0, 2.856e-01, -2.074e+00, 6.083e+00, -8.079e+00, 4.072e+00, 0.0, 0.0),
    4: (0.0, 3.807e-01, -2.068e+00, 5.98e+00, -6.837e+00, 2.927e+00, 0.0, 0.0),
    5: (-1.658, 2.424e-01, -5.114e-01, 9.155e-01, 4.578e-02, -4.114e-01, 0.0, 0.0),
    6: (7.078, 1.307e-01, -1.682e-01, 3.462e-01, -1.256e+00, 1.885e+00, -1.225e+00, 1.71e-01),
    7: (-4.724, -7.304e-02, 5.321e-02, 1.126e-02, -1.971e-02, -5.94e-02, 6.911e-02, -1.987e-02),
    8: (0.0, -3.067e-01, 1.163e-01, 7.651e-03, -6.27e-03, -2.89e-03, 1.432e-03, -1.573e-04),
    9: (-5.573, -1.933e-01, 1.19e-01, -5.932e-02, 1.89e-02, -3.379e-03, 2.234e-04, 7.61e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223062B2/example-2")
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
