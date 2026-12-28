"""US8773771B2/example-3: miniature camera lens, 4 elements, 3 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3 / 2.4
HALF_FIELD = 37.59

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.03, None),  # 1: stop
    (2.229, 0.76, (1.53368, 55.9)),
    (-1.462, 0.05, None),
    (-3.353, 0.4, (1.58366, 30.31)),
    (2.059, 0.44, None),  # 5
    (-3.763, 0.72, (1.53368, 55.9)),
    (-0.621, 0.11, None),
    (-7.308, 0.4, (1.53368, 55.9)),
    (0.798, 0.68, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.514, -8.12697e-02, -4.16126e-02, -2.31151e-01, 1.0028e-01, -3.39736e-02, 0.0, 0.0),
    3: (-10.904, -3.59641e-01, 3.53525e-01, -2.22629e-01, -2.40573e-02, 2.20672e-02, 0.0, 0.0),
    4: (-61.131, -2.5847e-01, 1.56163e-01, 2.42073e-01, -6.6067e-02, -6.01968e-02, 0.0, 0.0),
    5: (-12.191, 5.492e-02, -7.45112e-02, 4.08911e-02, 3.32303e-02, -6.79141e-03, 0.0, 0.0),
    6: (-3.13, -1.33869e-01, 3.47279e-01, -2.78762e-01, 7.26884e-02, 4.90912e-03, 3.78657e-03, -6.27607e-03),
    7: (-3.225, -2.91463e-01, 3.37034e-01, -1.0618e-01, 1.36846e-02, 9.02189e-04, 2.25666e-04, 3.13157e-04),
    9: (-7.007, -8.10539e-02, 2.18068e-02, -4.9541e-03, 4.16042e-04, -4.69055e-06, -9.02657e-07, -1.4425e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8773771B2/example-3")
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
