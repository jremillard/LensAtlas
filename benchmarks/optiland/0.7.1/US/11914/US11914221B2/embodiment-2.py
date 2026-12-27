"""US11914221B2/embodiment-2: miniature camera lens, 5 elements, 3.39 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.39 / 2.03
HALF_FIELD = 39.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.229, None),  # 1: stop
    (1.34, 0.533, (1.5444, 55.82)),
    (44.266, 0.124, None),
    (-23.376, 0.23, (1.661, 20.53)),
    (3.571, 0.287, None),  # 5
    (9.667, 0.286, (1.661, 20.53)),
    (8.742, 0.378, None),
    (-50.633, 0.478, (1.5346, 55.69)),
    (-1.31, 0.42, None),
    (-2.951, 0.3, (1.5346, 55.69)),  # 10
    (1.733, 0.32, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.078382, -1.404e-01, 1.1945e+00, -6.5616e+00, 2.0473e+01, -3.8247e+01, 4.1203e+01, -2.3369e+01, 5.144e+00, 0.0),
    3: (90.024, -5.5575e-02, -1.1793e-01, 6.003e-01, -1.4891e+00, 1.3154e+00, -4.3511e-01, 0.0, 0.0, 0.0),
    4: (-90.098, -3.7578e-02, 2.9428e-01, 7.0767e-01, -5.772e+00, 1.4411e+01, -1.7475e+01, 8.5131e+00, 0.0, 0.0),
    5: (16.807, -3.5553e-01, 5.4051e+00, -4.5767e+01, 2.4748e+02, -8.4e+02, 1.7843e+03, -2.3007e+03, 1.6438e+03, -4.9894e+02),
    6: (89.999, -3.0154e-01, -8.3878e-01, 1.0829e+01, -5.9492e+01, 1.917e+02, -3.7748e+02, 4.4725e+02, -2.9152e+02, 7.9614e+01),
    7: (59.294, -3.8566e-01, 1.045e+00, -4.4133e+00, 1.1766e+01, -1.8448e+01, 1.5616e+01, -4.5239e+00, -2.0144e+00, 1.198e+00),
    8: (-90.011, -1.0743e-02, 1.223e-01, -7.6476e-01, 1.6882e+00, -2.0916e+00, 1.5302e+00, -6.4791e-01, 1.4645e-01, -1.3667e-02),
    9: (-1.2472, 2.1211e-01, -2.9256e-01, 2.011e-01, 1.7135e-01, -3.6262e-01, 2.4376e-01, -8.2476e-02, 1.4194e-02, -9.883e-04),
    10: (-8.8712, -1.7668e-01, -1.8178e-01, 4.6245e-01, -3.5292e-01, 1.4461e-01, -3.5404e-02, 5.1918e-03, -4.211e-04, 1.4518e-05),
    11: (-6.7056, -2.3636e-01, 1.6237e-01, -7.6722e-02, 2.5726e-02, -6.0282e-03, 9.0906e-04, -7.5922e-05, 2.1141e-06, 7.4461e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11914221B2/embodiment-2")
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
