"""US9411130B2/embodiment-4: miniature camera lens, 6 elements, 7.505 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.505 / 1.88
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.384, 1.24, (1.53113, 55.75)),  # 1
    (-119.424, 0.1, None),
    (INF, 0.445, None),  # 3: stop
    (11.987, 0.58, (1.65055, 21.53)),
    (3.329, 0.454, None),  # 5
    (9.222, 0.7, (1.53113, 55.75)),
    (11.043, 0.15, None),
    (6.012, 0.71, (1.65055, 21.53)),
    (11.93, 0.746, None),
    (-73.806, 1.32, (1.53113, 55.75)),  # 10
    (-1.814, 0.288, None),
    (-11.137, 0.58, (1.53113, 55.75)),
    (1.839, 0.655, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.669e-04, 1.214e-04, 1.628e-05, 2.005e-06, 0.0),
    2: (0.0, 1.094e-03, 6.403e-04, -1.393e-04, 7.63e-06, 0.0),
    4: (0.0, -1.808e-02, 4.971e-03, -1.126e-03, 8.737e-05, 0.0),
    5: (0.0, -2.384e-02, 5.998e-03, -1.311e-03, 9.737e-05, 0.0),
    6: (0.0, -4.809e-03, -7.481e-04, 1.351e-04, -5.6e-07, 0.0),
    7: (0.0, -2.084e-02, 1.72e-03, 4.019e-05, 3.612e-05, 0.0),
    8: (0.0, -2.404e-02, 1.316e-03, 5.198e-04, -6.055e-05, 0.0),
    9: (0.0, -1.36e-02, 8.331e-04, 1.639e-04, -1.908e-05, 0.0),
    10: (0.0, -1.138e-02, 1.871e-03, -1.843e-04, 2.483e-06, 0.0),
    11: (-5.55, -1.235e-02, 3.108e-03, -2.178e-04, 3.846e-06, 0.0),
    12: (1.247, -1.234e-02, 1.988e-03, -1.019e-04, 1.752e-06, 0.0),
    13: (-7.849, -1.135e-02, 1.128e-03, -8.308e-05, 2.996e-06, -4.39e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9411130B2/embodiment-4")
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
