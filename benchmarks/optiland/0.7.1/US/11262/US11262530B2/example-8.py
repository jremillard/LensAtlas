"""US11262530B2/example-8: camera lens, 4 elements, 12 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 12 / 2.6
HALF_FIELD = 12.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (2.8946, 1.305, (1.544, 55.86)),
    (28.4522, 0.1973, None),
    (INF, -0.1634, None),  # 4: stop
    (15.3702, 0.3321, (1.661, 20.37)),  # 5
    (4.9478, 1.477, None),
    (4.0881, 0.7572, (1.535, 55.66)),
    (3.0544, 1.012, None),
    (INF, 0.3688, (1.661, 20.37)),
    (INF, 0.0641, None),  # 10
    (6.0643, 0.3, (1.535, 55.66)),
    (4.9352, 0.788, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 3.9956, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.771667e-03, 3.195294e-04, -1.090329e-04, -9.725341e-06, 0.0, 0.0, 0.0),
    3: (0.0, -2.193891e-03, 1.246537e-03, -1.543791e-04, -1.833102e-05, 1.285392e-06, 1.794405e-07, 0.0),
    5: (0.0, -5.317759e-03, 2.939068e-03, 2.105347e-04, -1.265847e-04, 6.159471e-06, 0.0, 0.0),
    6: (-6.05, -1.550873e-03, 6.027491e-03, -1.346818e-03, 2.345925e-04, 8.236647e-05, -5.221581e-05, 5.969376e-06),
    7: (0.0, -8.469342e-03, -1.649764e-02, 3.186224e-02, -2.148406e-02, 7.791396e-03, -1.431143e-03, 9.824146e-05),
    8: (0.0, -4.040501e-02, 3.020201e-02, -1.180549e-02, 2.866936e-03, 1.105435e-03, -4.147172e-04, 0.0),
    9: (0.0, -8.016024e-02, 2.955546e-02, 2.642715e-02, -7.639896e-02, 5.817589e-02, -1.953787e-02, 2.503901e-03),
    10: (0.0, -2.469279e-01, 3.53842e-01, -2.969362e-01, 1.287777e-01, -2.688228e-02, 1.543597e-03, 1.824327e-04),
    11: (0.0, -3.287085e-01, 3.987325e-01, -3.033254e-01, 1.307088e-01, -3.164461e-02, 4.061342e-03, -2.167431e-04),
    12: (-9.0, -1.02171e-01, 3.814934e-02, 1.324256e-03, -1.158606e-02, 5.710189e-03, -1.170815e-03, 8.868237e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262530B2/example-8")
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
