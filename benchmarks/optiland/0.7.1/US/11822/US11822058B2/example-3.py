"""US11822058B2/example-3: wide-angle lens, 6 elements, 1.5 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.5 / 2.44
HALF_FIELD = 75.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-15.7782, 0.2573, (1.544, 55.93)),  # 1
    (0.8571, 0.4753, None),
    (5.3716, 0.2934, (1.671, 19.24)),
    (8.8138, 0.0397, None),
    (INF, -0.0179, None),  # 5: stop
    (6.3437, 0.366, (1.535, 55.69)),
    (-1.2829, 0.02, None),
    (1.6142, 0.5538, (1.544, 55.93)),
    (-1.5129, 0.1491, None),
    (-1.3033, 0.296, (1.661, 20.37)),  # 10
    (-55.1172, 0.2602, None),
    (1.8403, 0.591, (1.535, 55.69)),
    (1.8187, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.5736, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.100101e-02, -7.175472e-02, 5.041496e-02, -1.211133e-02, -5.047186e-03, 3.045537e-03, -1.927037e-04),
    2: (0.0, 5.148214e-02, 1.559189e+00, -6.871485e+00, 1.093987e+01, 1.814667e+01, -5.477241e+01, 5.664552e+00),
    3: (0.0, -6.631478e-01, -1.850658e+00, 5.899515e+00, -1.267524e+01, -1.460447e+01, 7.666611e+01, -2.42575e+01),
    4: (0.0, -4.955781e-01, -1.304814e-01, 6.626358e-01, 9.497125e+00, -5.985966e+01, 6.866293e+01, 7.676789e+01),
    6: (0.0, 2.860711e-01, 1.136973e+00, -7.961507e-01, -3.273786e+00, 6.748977e+00, -3.731544e+00, 2.955817e+00),
    7: (0.0, 2.045092e-01, 1.015554e-02, 2.769422e+00, -2.566913e+00, 1.101432e+00, -1.108949e+00, 1.264768e+00),
    8: (0.0, -3.426587e-02, 7.480559e-01, -7.950893e+00, 4.650742e+01, -1.385378e+02, 2.063263e+02, -1.250297e+02),
    9: (0.0, 1.011078e-02, -4.296558e-01, 2.376958e+00, -9.460228e-01, -9.733178e+00, 2.177632e+01, -1.55535e+01),
    10: (0.0, 2.806826e-01, 3.891458e-01, -8.228757e+00, 4.115442e+01, -1.043808e+02, 1.265045e+02, -5.756945e+01),
    11: (0.0, 3.101621e-01, 4.042008e-01, -2.019873e+00, 5.090251e+00, -9.063464e+00, 8.956265e+00, -3.548119e+00),
    12: (0.0, -4.938943e-01, 9.032333e-01, -1.803445e+00, 2.562828e+00, -2.191142e+00, 9.866332e-01, -1.784622e-01),
    13: (0.0, -3.455138e-01, 3.223566e-01, -3.193474e-01, 1.923516e-01, -5.751701e-02, 2.854825e-03, 1.31652e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11822058B2/example-3")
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
