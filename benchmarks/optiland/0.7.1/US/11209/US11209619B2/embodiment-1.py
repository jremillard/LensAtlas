"""US11209619B2/embodiment-1: miniature camera lens, 3 elements, 2.294 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.294 / 2.2
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (1.15, 0.462, (1.5446, 56.04)),
    (60.597, 0.262, None),
    (-0.872, 0.275, (1.6614, 20.41)),
    (-1.317, 0.378, None),  # 5
    (1.084, 0.61, (1.5352, 56.12)),
    (1.292, 0.674, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.126, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-16.761, 1.6045e+00, -1.3804e+01, 1.1118e+02, -6.1263e+02, 1.9807e+03, -3.4017e+03, 2.3101e+03),
    3: (113.6, -8.8585e-01, 9.5547e+00, -1.4087e+02, 1.1337e+03, -5.3207e+03, 1.3348e+04, -1.3743e+04),
    4: (0.23177, -1.551e+00, 1.9036e+01, -2.2981e+02, 1.7763e+03, -7.5054e+03, 1.6743e+04, -1.5548e+04),
    5: (-9.9335, -1.2056e+00, -2.4897e-01, 3.2685e+01, -1.7375e+02, 4.9791e+02, -6.9349e+02, 3.502e+02),
    6: (-8.858, -2.0187e-01, -1.3561e-01, 4.3574e-01, -3.4386e-01, 1.0088e-01, -1.8201e-03, -2.4415e-03),
    7: (-0.86872, -3.9344e-01, 9.0666e-02, 1.797e-01, -2.6684e-01, 1.6407e-01, -4.9303e-02, 5.8234e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209619B2/embodiment-1")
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
