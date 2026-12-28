"""US11567296B2/embodiment-3: miniature camera lens, 4 elements, 2.683 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.683 / 2.01
HALF_FIELD = 39.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.135, None),  # 1: stop
    (1.367, 0.554, (1.5444, 55.82)),
    (5.877, 0.395, None),
    (-4.972, 0.329, (1.661, 20.53)),
    (8.427, 0.1, None),  # 5
    (-8.509, 0.811, (1.5444, 55.82)),
    (-0.688, 0.06, None),
    (3.088, 0.413, (1.5346, 55.69)),
    (0.615, 0.375, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0409, 9.6256e-02, 3.0749e-01, -1.69e+00, 6.1703e+00, -1.9161e+01, 3.5489e+01, -2.6619e+01),
    3: (37.713, -1.4642e-01, 3.6009e-01, -2.7363e+00, 9.3108e+00, -2.1217e+01, 2.6666e+01, -1.4389e+01),
    4: (39.85, -3.6081e-01, 1.0537e-01, -1.7065e+00, 1.0564e+01, -3.1648e+01, 4.4795e+01, -2.2502e+01),
    5: (-258.92, -2.8975e-01, 3.9285e-01, -7.2105e-01, 1.5405e+00, -2.8428e+00, 2.972e+00, -1.1036e+00),
    6: (44.701, -2.2829e-02, -2.4956e-02, 5.1726e-01, -1.0965e+00, 1.0999e+00, -5.7376e-01, 1.2778e-01),
    7: (-3.9488, -4.1008e-01, 1.006e+00, -1.9422e+00, 2.4824e+00, -1.7017e+00, 5.7335e-01, -7.5131e-02),
    8: (-141.22, -1.3736e-01, -7.6177e-03, 9.1477e-02, -5.6685e-02, 1.6041e-02, -2.203e-03, 1.1183e-04),
    9: (-4.9791, -1.6565e-01, 1.2421e-01, -7.4134e-02, 3.0432e-02, -7.9012e-03, 1.1581e-03, -7.2234e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567296B2/embodiment-3")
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
