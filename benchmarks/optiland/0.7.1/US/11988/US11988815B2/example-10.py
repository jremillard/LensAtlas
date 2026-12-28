"""US11988815B2/example-10: wide-angle lens, 5 elements, 2.89 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 2
HALF_FIELD = 48.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.067, None),  # 1: stop
    (2.0198, 0.4182, (1.535, 55.69)),
    (9.376, 0.2952, None),
    (33.6508, 0.45, (1.535, 55.69)),
    (-4.3352, 0.2762, None),  # 5
    (-1.4323, 0.3316, (1.671, 19.24)),
    (-3.0353, 0.055, None),
    (-329.1179, 0.4646, (1.544, 55.93)),
    (-1.9648, 0.05, None),
    (INF, 0.323, (1.535, 55.69)),  # 10
    (INF, 0.1156, None),
    (0.9979, 0.4184, (1.614, 25.59)),
    (0.7124, 0.5432, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.4225, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.396627, -8.812193e-02, 5.063749e-01, -7.626183e+00, 4.85419e+01, -1.762506e+02, 3.679086e+02, -4.163666e+02, 2.064688e+02, -1.350499e+01),
    3: (0.0, -1.228381e-01, 1.520879e-01, -3.130961e+00, 2.150583e+01, -8.726167e+01, 2.091941e+02, -2.936265e+02, 2.23932e+02, -7.177253e+01),
    4: (0.0, -2.297164e-01, 1.293273e+00, -8.903491e+00, 3.178516e+01, -6.785474e+01, 8.510105e+01, -5.950615e+01, 2.175801e+01, -3.891827e+00),
    5: (0.0, -7.066794e-02, -1.378388e+00, 1.073147e+01, -4.588032e+01, 1.157694e+02, -1.801433e+02, 1.693052e+02, -8.754804e+01, 1.899342e+01),
    6: (0.0, -3.907471e-01, -4.329788e-01, 9.47482e+00, -4.157779e+01, 9.990876e+01, -1.468488e+02, 1.315768e+02, -6.577864e+01, 1.399204e+01),
    7: (0.0, -2.028362e-01, -2.868314e-01, 2.483961e+00, -7.529904e+00, 1.278841e+01, -1.289532e+01, 7.716881e+00, -2.541274e+00, 3.559566e-01),
    8: (0.0, 4.249879e-01, -4.97037e-01, 3.121089e-01, -2.125682e-01, 1.737334e-01, -1.038958e-01, 3.591356e-02, -6.41212e-03, 4.582272e-04),
    9: (0.0, 6.173496e-01, -3.027078e-01, -1.983579e-01, 3.354547e-01, -1.984833e-01, 6.499883e-02, -1.24413e-02, 1.304585e-03, -5.741306e-05),
    10: (-1.08695, 6.665379e-01, -1.064031e+00, 1.023678e+00, -7.013839e-01, 3.336004e-01, -1.045841e-01, 2.025252e-02, -2.174767e-03, 9.861593e-05),
    11: (0.0, 4.694205e-01, -5.765304e-01, 3.788347e-01, -1.744306e-01, 6.073431e-02, -1.571725e-02, 2.772941e-03, -2.909038e-04, 1.355634e-05),
    12: (-2.129474, -1.572526e-01, -3.924341e-02, 1.261752e-01, -1.07012e-01, 4.768947e-02, -1.213225e-02, 1.770302e-03, -1.381907e-04, 4.483656e-06),
    13: (-2.61039, -1.623929e-01, 7.573064e-02, -2.264977e-02, 3.499517e-03, -2.506053e-04, 3.051881e-05, -8.64375e-06, 1.031354e-06, -4.107781e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11988815B2/example-10")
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
