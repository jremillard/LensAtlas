"""US9411130B2/embodiment-6: miniature camera lens, 6 elements, 7.499 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.499 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.254, 1.3, (1.53113, 55.75)),  # 1
    (-168.863, 0.1, None),
    (INF, 0.279, None),  # 3: stop
    (7.368, 0.58, (1.65055, 21.53)),
    (3.086, 0.683, None),  # 5
    (13.524, 0.81, (1.53113, 55.75)),
    (15.937, 0.187, None),
    (10.98, 0.65, (1.65055, 21.53)),
    (11.283, 0.448, None),
    (49.961, 1.54, (1.53113, 55.75)),  # 10
    (-1.223, 0.15, None),
    (-5.82, 0.58, (1.53113, 55.75)),
    (1.315, 0.693, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.624e-04, 2.379e-04, -2.297e-05, 1.041e-05, 0.0),
    2: (0.0, 8.828e-04, 1.019e-03, -2.116e-04, 1.383e-05, 0.0),
    4: (0.0, -1.694e-02, 4.645e-03, -9.747e-04, 6.047e-05, 0.0),
    5: (0.0, -2.088e-02, 5.705e-03, -1.185e-03, 1.171e-04, 0.0),
    6: (0.0, -6.293e-03, -5.25e-04, -1.075e-04, -1.686e-05, 0.0),
    7: (0.0, -2.06e-02, 1.954e-03, -4.099e-04, 3.549e-05, 0.0),
    8: (0.0, -3.143e-02, 9.862e-04, 7.177e-04, -6.576e-05, 0.0),
    9: (0.0, -2.538e-02, 1.206e-03, 1.758e-04, -1.109e-05, 0.0),
    10: (0.0, -1.537e-02, 2.332e-03, -2.535e-04, 8.048e-06, 0.0),
    11: (-4.537, -1.962e-02, 4.913e-03, -3.619e-04, 7.981e-06, 0.0),
    12: (0.523, -5.214e-03, 1.608e-03, -9.109e-05, 1.796e-06, 0.0),
    13: (-8.587, -1.201e-02, 1.357e-03, -1.009e-04, 3.645e-06, -5.17e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9411130B2/embodiment-6")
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
