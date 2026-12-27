"""US11262530B2/example-4: miniature camera lens, 4 elements, 9.9 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 9.9 / 2.6
HALF_FIELD = 14.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (2.5308, 1.134, (1.544, 55.86)),
    (-2069.028, 0.0975, None),
    (INF, 0.0047, None),  # 4: stop
    (17.3664, 0.439, (1.661, 20.37)),  # 5
    (4.5432, 1.3411, None),
    (4.6866, 0.3, (1.535, 55.66)),
    (2.503, 0.9396, None),
    (INF, 0.4282, (1.661, 20.37)),
    (INF, 0.1304, None),  # 10
    (2.9368, 0.3263, (1.535, 55.66)),
    (3.2383, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.3217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.107324e-04, 2.805118e-05, -4.668923e-04, 8.151119e-05, 0.0, 0.0, 0.0),
    3: (0.0, -7.557835e-03, 3.586297e-03, -2.452053e-04, -2.706636e-05, -3.373375e-06, 6.170776e-08, 0.0),
    5: (0.0, -1.848474e-02, 1.681657e-02, -4.109219e-03, 4.807371e-04, -5.734298e-05, 0.0, 0.0),
    6: (-6.08, -5.114836e-03, 2.319237e-02, -9.474571e-03, 3.843876e-03, -1.406831e-03, 2.416671e-04, -1.70504e-05),
    7: (0.0, -1.254475e-01, 1.006195e-01, -1.503095e-02, -2.213184e-02, 1.726926e-02, -5.044697e-03, 4.88743e-04),
    8: (0.0, -1.630424e-01, 1.333784e-01, -4.349255e-02, -2.453462e-03, 8.650524e-03, -2.11324e-03, 0.0),
    9: (0.0, -6.627008e-02, 1.572419e-03, 5.137366e-02, -7.350033e-02, 4.442658e-02, -1.348266e-02, 1.716118e-03),
    10: (0.0, -2.146244e-01, 2.515114e-01, -1.804595e-01, 7.041214e-02, -1.508759e-02, 1.554788e-03, -3.255704e-05),
    11: (0.0, -3.996676e-01, 3.707728e-01, -2.364812e-01, 8.748925e-02, -1.784329e-02, 1.892217e-03, -8.35774e-05),
    12: (-9.0, -1.758609e-01, 1.183279e-01, -6.281345e-02, 2.075816e-02, -3.906984e-03, 3.668059e-04, -1.169629e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262530B2/example-4")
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
