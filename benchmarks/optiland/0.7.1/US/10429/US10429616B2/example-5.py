"""US10429616B2/example-5: miniature camera lens, 5 elements, 3.83 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 2.09
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2325, None),  # 1: stop
    (1.58472, 0.55993, (1.544, 55.86)),
    (7.18953, 0.03498, None),
    (3.38475, 0.24, (1.65, 21.54)),
    (1.97547, 0.29382, None),  # 5
    (8.00259, 0.47043, (1.535, 55.66)),
    (-200.0, 0.429, None),
    (-5.04379, 0.625, (1.535, 55.66)),
    (-1.0164, 0.1124, None),
    (-3.648, 0.73, (1.535, 55.66)),  # 10
    (1.38464, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.462133e-02, -8.100385e-02, 1.527277e-01, -1.114816e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.520495e-01, 9.956436e-01, -1.227163e+00, 4.819144e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.558266e-01, 1.285353e+00, -1.569546e+00, 6.480302e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.917159e-01, 5.232698e-01, -5.328908e-01, 2.230817e-01, 0.0, 0.0, 0.0),
    6: (0.0, -1.416674e-01, 9.210716e-02, -1.419365e-01, 1.704104e-01, -2.772339e-02, 0.0, 0.0),
    7: (0.0, -7.419507e-02, -9.551791e-02, 1.570541e-01, -1.806943e-01, 9.38625e-02, 0.0, 0.0),
    8: (0.0, 3.972596e-02, -1.933768e-01, 3.265343e-01, -3.962153e-01, 2.765839e-01, -1.047059e-01, 1.69551e-02),
    9: (-4.95371, -1.876714e-01, 2.672734e-01, -2.947786e-01, 2.380602e-01, -1.077455e-01, 2.423403e-02, -2.131588e-03),
    10: (0.0, -8.75203e-02, 1.122953e-02, 2.901561e-02, -1.346353e-02, 2.287431e-03, -1.332263e-04, -9.6203e-07),
    11: (-9.307535, -7.903379e-02, 3.552642e-02, -1.28963e-02, 3.063509e-03, -4.58578e-04, 3.82024e-05, -1.316394e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429616B2/example-5")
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
