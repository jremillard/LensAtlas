"""US12566315B2/embodiment-2: telephoto lens, 4 elements, 11.77 mm, f/3.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.77 / 3.46
HALF_FIELD = 9.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.426, None),  # 1: stop
    (3.195, 1.503, (1.5444, 55.82)),
    (-14.09, 0.1, None),
    (-6.442, 0.998, (1.64, 23.54)),
    (29.81, 1.553, None),  # 5
    (-29.179, 0.656, (1.5444, 55.82)),
    (7.564, 0.054, None),
    (3.451, 1.183, (1.661, 20.53)),
    (3.761, 3.842, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.951, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.82571, -5.8435e-03, -3.9571e-03, 6.1007e-03, -5.4417e-03, 2.4167e-03, -4.7544e-04, -1.4308e-05, 2.069e-05, -2.3548e-06),
    3: (-10.843, 2.7785e-02, -1.5124e-01, 3.72e-01, -4.931e-01, 3.845e-01, -1.8234e-01, 5.1711e-02, -8.0537e-03, 5.2908e-04),
    4: (-33.67, 3.0882e-02, -1.4917e-01, 3.7605e-01, -5.1885e-01, 4.2304e-01, -2.102e-01, 6.2566e-02, -1.0246e-02, 7.0932e-04),
    5: (-98.938, 2.7064e-02, -5.4051e-02, 1.3391e-01, -2.2818e-01, 2.3868e-01, -1.5369e-01, 5.94e-02, -1.2614e-02, 1.1286e-03),
    6: (38.74, 8.1156e-02, -1.5587e-01, 3.788e-01, -7.8733e-01, 1.1164e+00, -1.0295e+00, 5.8409e-01, -1.8357e-01, 2.4274e-02),
    7: (25.454, 1.3737e-01, -5.4745e-01, 1.7164e+00, -3.594e+00, 4.9759e+00, -4.4672e+00, 2.4724e+00, -7.6096e-01, 9.9138e-02),
    8: (0.62607, 2.27e-02, -3.8378e-01, 1.3326e+00, -2.8443e+00, 3.9446e+00, -3.511e+00, 1.9167e+00, -5.8094e-01, 7.4594e-02),
    9: (-44.34, 6.1575e-02, -1.6122e-01, 3.2356e-01, -5.1576e-01, 5.8571e-01, -4.443e-01, 2.1177e-01, -5.7084e-02, 6.6227e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12566315B2/embodiment-2")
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
