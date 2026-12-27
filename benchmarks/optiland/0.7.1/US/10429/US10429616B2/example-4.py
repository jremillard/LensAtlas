"""US10429616B2/example-4: miniature camera lens, 5 elements, 3.92 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.92 / 2.08
HALF_FIELD = 39.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.30501, None),  # 1: stop
    (1.468, 0.55834, (1.544, 55.86)),
    (3.93602, 0.10029, None),
    (3.0506, 0.24, (1.65, 21.54)),
    (2.0, 0.261, None),  # 5
    (5.80615, 0.48839, (1.535, 55.66)),
    (-200.0, 0.45017, None),
    (-3.6002, 0.5913, (1.535, 55.66)),
    (-0.97127, 0.05, None),
    (-3.96086, 0.755, (1.535, 55.66)),  # 10
    (1.30408, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.44436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 3.340983e-03, -9.074487e-04, 1.934225e-02, -3.491802e-03, 0.0, 0.0, 0.0),
    3: (0.0, -1.541695e-01, 2.298893e-01, -8.550991e-02, -4.518595e-02, 0.0, 0.0, 0.0),
    4: (0.0, -3.193269e-01, 5.19582e-01, -3.211624e-01, 9.594125e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.270911e-01, 4.368899e-01, -2.714883e-01, 7.685172e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.233168e-01, 1.478043e-02, 1.40047e-02, 1.610789e-02, 1.498791e-02, 0.0, 0.0),
    7: (0.0, -5.874683e-02, -5.717421e-02, 4.524631e-02, -5.570491e-02, 3.858503e-02, 0.0, 0.0),
    8: (0.0, 5.186728e-02, -1.079081e-01, 1.419318e-01, -1.812094e-01, 1.355319e-01, -5.953312e-02, 1.157691e-02),
    9: (-2.399836, 9.629135e-02, -1.906765e-01, 2.144282e-01, -1.097595e-01, 2.694781e-02, -2.843158e-03, 6.311781e-05),
    10: (0.0, -9.538889e-02, 1.149096e-02, 2.921532e-02, -1.343619e-02, 2.272898e-03, -1.297585e-04, -1.446658e-06),
    11: (-9.29336, -8.925838e-02, 4.363381e-02, -1.72535e-02, 4.387023e-03, -6.917903e-04, 5.944739e-05, -2.060227e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429616B2/example-4")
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
