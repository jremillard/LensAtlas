"""US12253653B2/embodiment-4: wide-angle lens, 4 elements, 2.092 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.092 / 2.2
HALF_FIELD = 47.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1: stop
    (2.19, 0.545, (1.67, 19.39)),
    (1.357, 0.237, None),
    (3.526, 1.451, (1.5444, 55.82)),
    (2.913, 0.032, None),  # 5
    (1.365, 1.051, (1.5444, 55.82)),
    (-0.947, 0.037, None),
    (2.066, 0.53, (1.67, 19.39)),
    (0.744, 0.443, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.449, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-25.685, 3.6343e-01, 4.158e-01, -6.311e+00, 3.1086e+01, -8.6915e+01, 1.4855e+02, -1.5305e+02, 8.7331e+01, -2.121e+01),
    3: (-11.296, 1.1169e+00, -3.5058e+00, 5.6242e+01, -6.9683e+02, 5.5758e+03, -2.7397e+04, 8.0326e+04, -1.2803e+05, 8.443e+04),
    4: (-13.423, 2.7579e-01, -5.5162e+00, 1.4157e+02, -2.0989e+03, 1.9312e+04, -1.1063e+05, 3.8138e+05, -7.2075e+05, 5.7127e+05),
    5: (-83.68, 3.9166e-01, -5.0118e+00, 1.7068e+01, -3.7231e+01, 5.4712e+01, -5.368e+01, 3.3828e+01, -1.2447e+01, 2.0526e+00),
    6: (-1.7761, 3.0533e-01, -3.0198e+00, 9.6949e+00, -1.9405e+01, 2.5184e+01, -2.1123e+01, 1.104e+01, -3.2663e+00, 4.1694e-01),
    7: (-3.945, 4.7389e-01, -1.5582e+00, 3.5672e+00, -6.1209e+00, 6.9827e+00, -5.0569e+00, 2.2337e+00, -5.4894e-01, 5.7526e-02),
    8: (-0.8541, 4.8276e-02, -1.2308e+00, 1.9858e+00, -2.4341e+00, 2.3379e+00, -1.5071e+00, 5.8754e-01, -1.2389e-01, 1.0806e-02),
    9: (-4.0634, -1.0805e-01, -2.2239e-01, 4.1752e-01, -3.6331e-01, 1.8958e-01, -6.1798e-02, 1.2318e-02, -1.3761e-03, 6.6241e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12253653B2/embodiment-4")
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
