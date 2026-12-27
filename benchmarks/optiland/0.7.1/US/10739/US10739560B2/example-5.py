"""US10739560B2/example-5: wide-angle lens, 6 elements, 2.68 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.68 / 1.82
HALF_FIELD = 49.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.6783, 0.4204, (1.6142, 25.577)),  # 1
    (-2.6427, 0.02, None),
    (1.3527, 0.2641, (1.6607, 20.365)),
    (1.0274, 0.2358, None),
    (INF, 0.1152, None),  # 5: stop
    (3.3397, 0.62, (1.5348, 55.664)),
    (-1.905, 0.3908, None),
    (-1.1077, 0.3, (1.6607, 20.365)),
    (-2.2738, 0.03, None),
    (-1.3961, 0.3849, (1.5443, 55.865)),  # 10
    (-1.5019, 0.02, None),
    (1.0706, 0.88, (1.5348, 55.664)),
    (1.3446, 0.4, None),
    (INF, 0.21, (1.5168, 64.198)),
    (INF, 0.5963, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 1.763891e-01, -1.70808e-01, 1.668915e-01, -1.153057e-01, 5.062372e-02, -1.24905e-02, 1.30558e-03),
    2: (-1.0, 3.35957e-01, -4.853198e-01, 6.279517e-01, -5.696096e-01, 3.275293e-01, -1.065001e-01, 1.484487e-02),
    3: (0.0, -2.977206e-01, 4.7827e-01, -1.730987e+00, 3.731013e+00, -4.837674e+00, 3.460509e+00, -1.024471e+00),
    4: (0.0, -7.316771e-01, 2.349537e+00, -1.061686e+01, 3.41357e+01, -6.841691e+01, 7.536161e+01, -3.344554e+01),
    6: (0.0, -2.236595e-02, 1.707712e-02, -6.624418e-01, 2.824043e+00, -7.273301e+00, 8.793461e+00, -3.799552e+00),
    7: (0.5068538, -1.64937e-01, 5.129118e-02, -1.025262e-01, -8.737474e-01, 3.007893e+00, -4.037129e+00, 2.01863e+00),
    8: (0.0, -8.640003e-01, 2.647624e+00, -5.424433e+00, 8.665834e+00, -8.094077e+00, 4.172015e+00, -9.417358e-01),
    9: (-13.45068, -9.669597e-01, 3.209783e+00, -7.210068e+00, 9.825922e+00, -7.776085e+00, 3.380741e+00, -6.264613e-01),
    10: (0.0, 7.982182e-01, -8.997266e-01, 4.479297e-01, 6.665476e-03, -1.314307e-01, 5.826676e-02, -4.313557e-03),
    11: (0.0, 8.476812e-02, 8.003295e-02, 1.914663e-01, -5.266481e-01, 4.565622e-01, -1.735752e-01, 2.507036e-02),
    12: (-8.770243, -1.354966e-01, 1.579885e-02, 2.570789e-02, -1.397034e-02, 3.28322e-03, -3.897709e-04, 1.924453e-05),
    13: (-0.7471994, -2.52368e-01, 1.063391e-01, -3.87307e-02, 9.574203e-03, -1.503917e-03, 1.339639e-04, -5.225081e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739560B2/example-5")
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
