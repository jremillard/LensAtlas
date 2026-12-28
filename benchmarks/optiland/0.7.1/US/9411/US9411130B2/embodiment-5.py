"""US9411130B2/embodiment-5: miniature camera lens, 6 elements, 7.504 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.504 / 1.88
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.398, 1.26, (1.53113, 55.75)),  # 1
    (-24.515, 0.1, None),
    (INF, 0.135, None),  # 3: stop
    (4.927, 0.6, (1.65055, 21.53)),
    (2.475, 0.816, None),  # 5
    (-98.855, 0.88, (1.53113, 55.75)),
    (-18.588, 0.15, None),
    (10.78, 0.63, (1.65055, 21.53)),
    (11.46, 0.464, None),
    (-11.723, 1.0, (1.53113, 55.75)),  # 10
    (-3.053, 0.15, None),
    (8.268, 1.12, (1.53113, 55.75)),
    (2.427, 0.67, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.256e-04, -8.649e-05, 3.22e-05, -3.001e-06, 0.0),
    2: (0.0, 2.341e-03, 9.344e-04, -3.183e-04, 3.061e-05, 0.0),
    4: (0.0, -1.829e-02, 4.958e-03, -1.063e-03, 8.783e-05, 0.0),
    5: (0.0, -2.741e-02, 5.649e-03, -1.187e-03, 1.075e-04, 0.0),
    6: (0.0, -5.129e-03, -3.758e-04, 4.468e-05, 9.191e-05, 0.0),
    7: (0.0, -2.051e-02, 1.16e-03, 2.48e-05, 6.134e-05, 0.0),
    8: (0.0, -2.352e-02, 3.7e-04, 5.309e-04, -5.273e-05, 0.0),
    9: (0.0, -2.057e-02, 1.136e-03, 1.409e-04, -1.441e-05, 0.0),
    10: (0.0, -1.1e-02, 1.633e-03, -5.138e-05, -7.724e-07, 0.0),
    11: (-6.384, -7.934e-03, 2.72e-03, -2.21e-04, 5.83e-06, 0.0),
    12: (-12.19, -1.848e-02, 2.102e-03, -9.82e-05, 1.667e-06, 0.0),
    13: (-5.346, -1.213e-02, 1.124e-03, -8.094e-05, 2.996e-06, -4.82e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9411130B2/embodiment-5")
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
