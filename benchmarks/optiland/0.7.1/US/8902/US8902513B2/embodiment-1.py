"""US8902513B2/embodiment-1: miniature camera lens, 3 elements, 1.431 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.431 / 2.43
HALF_FIELD = 35.74

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1175, None),  # 1: stop
    (0.44, 0.25, (1.5438, 55.57)),
    (1.002, 0.25, None),
    (-0.535, 0.18, (1.5438, 55.57)),
    (-0.572, 0.02, None),  # 5
    (2.233, 0.25, (1.5438, 55.57)),
    (1.257, 0.06, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.1, None),
    (INF, 0.4, (1.5168, 64.2)),  # 10
    (INF, 0.037, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.082, 1.54e+00, 1.846e+01, -1.391e+02, 1.077e+03, 0.0, 0.0),
    3: (2.009, 1.331e+00, -1.325e+01, 3.885e+02, -2.456e+03, 0.0, 0.0),
    4: (2.564, 3.955e+00, -1.783e+02, 4.741e+03, -6.095e+04, 3.195e+05, 0.0),
    5: (-1.204, -7.731e-01, -5.933e-01, -6.216e+01, 1.307e+03, -4.9e+03, 3.1e+01),
    6: (3.045, -3.304e+00, 1.175e+01, -2.103e+01, 2.777e+01, -3.234e+01, 2.084e+01),
    7: (-3.849, -2.202e+00, 5.552e+00, -1.297e+01, 1.872e+01, -2.197e+01, 1.776e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8902513B2/embodiment-1")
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
