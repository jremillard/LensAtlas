"""US8773771B2/example-9: miniature camera lens, 4 elements, 2.99 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.99 / 2.5
HALF_FIELD = 37.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (2.222, 0.75, (1.53368, 55.9)),
    (-1.464, 0.05, None),
    (-3.359, 0.41, (1.58366, 30.31)),
    (2.058, 0.44, None),  # 5
    (-3.72, 0.74, (1.53368, 55.9)),
    (-0.62, 0.11, None),
    (-7.332, 0.4, (1.53368, 55.9)),
    (0.798, 0.68, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.382, -8.39984e-02, -4.00715e-02, -2.32847e-01, 9.21794e-02, -5.00696e-02, 0.0, 0.0),
    3: (-11.244, -3.61412e-01, 3.52396e-01, -2.22552e-01, -3.05449e-02, -1.21648e-02, 0.0, 0.0),
    4: (-63.354, -2.52595e-01, 1.62626e-01, 2.31615e-01, -8.98057e-02, -4.32192e-02, 0.0, 0.0),
    5: (-12.2, 5.49801e-02, -7.4469e-02, 3.91594e-02, 2.66605e-02, -6.31817e-03, 0.0, 0.0),
    6: (-2.432, -1.35459e-01, 3.4533e-01, -2.81284e-01, 7.03665e-02, 2.92459e-03, 1.93672e-03, -8.07542e-03),
    7: (-3.251, -2.94075e-01, 3.35069e-01, -1.0705e-01, 1.34157e-02, 8.54903e-04, 2.39373e-04, 3.43445e-04),
    8: (0.887, -1.63656e-04, -1.09321e-05, -9.97062e-06, -9.19578e-06, 0.0, 0.0, 0.0),
    9: (-7.157, -8.1282e-02, 2.17617e-02, -4.97833e-03, 4.09491e-04, -6.11565e-06, -1.21975e-06, -1.48942e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8773771B2/example-9")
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
