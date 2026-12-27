"""US9494773B2/embodiment-4: miniature camera lens, 5 elements, 3.83 mm, f/2.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 2.34
HALF_FIELD = 35.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.145, None),  # 1: stop
    (1.643, 0.559, (1.5441, 55.98)),
    (-10.528, 0.025, None),
    (6.987, 0.3, (1.6355, 23.91)),
    (2.022, 0.476, None),  # 5
    (-9.746, 0.422, (1.5441, 55.98)),
    (-2.99, 0.157, None),
    (-1.273, 0.324, (1.5441, 55.98)),
    (-1.434, 0.234, None),
    (2.417, 0.89, (1.5441, 55.98)),  # 10
    (1.493, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.708, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.761, 2.686e-02, 2.299e-02, -7.311e-02, -8.653e-02, 7.55e-02, 0.0, 0.0),
    3: (99.0, 6.502e-02, -2.721e-01, 2.035e-01, -1.121e-01, 8.868e-02, 0.0, 0.0),
    4: (0.0, 3.011e-02, -4.555e-02, -1.602e-01, 2.693e-01, -1.523e-02, 0.0, 0.0),
    5: (2.006, -4.847e-02, 2.204e-01, -4.034e-01, 3.051e-01, -3.165e-02, 0.0, 0.0),
    6: (-8.958, -1.317e-01, -2.418e-02, 1.716e-01, -8.039e-02, -4.69e-02, 2.336e-02, 0.0),
    7: (0.0, -6.512e-02, -6.219e-02, 1.107e-01, -3.653e-02, 1.414e-03, 2.051e-03, 0.0),
    8: (-5.397, 8.454e-02, -2.477e-02, -7.272e-02, 7.916e-02, -2.062e-02, -2.242e-05, 0.0),
    9: (-6.045, -7.363e-02, 1.556e-01, -1.627e-01, 8.814e-02, -1.84e-02, 5.937e-04, 0.0),
    10: (0.0, -2.501e-01, 6.296e-02, -4.865e-03, 8.702e-05, -4.462e-05, -2.153e-07, 0.0),
    11: (-2.659, -1.452e-01, 6.529e-02, -2.205e-02, 4.782e-03, -5.934e-04, 3.308e-05, -2.681e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9494773B2/embodiment-4")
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
