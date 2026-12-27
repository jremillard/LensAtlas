"""US11668900B2/embodiment-2: wide-angle lens, 5 elements, 1.951 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.951 / 2.45
HALF_FIELD = 52.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.008, None),  # 1: stop
    (2.522, 0.341, (1.5444, 55.82)),
    (-8.6, 0.064, None),
    (-1.612, 0.223, (1.5444, 55.82)),
    (-0.854, 0.03, None),  # 5
    (5.962, 0.23, (1.67, 19.39)),
    (1.869, 0.296, None),
    (-0.927, 0.632, (1.5346, 55.69)),
    (-0.47, 0.031, None),
    (2.275, 0.421, (1.67, 19.39)),  # 10
    (0.632, 0.478, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-14.084, -2.6916e-01, 4.6413e+00, -1.788e+02, 3.4893e+03, -4.1618e+04, 3.0411e+05, -1.3213e+06, 3.0993e+06, -2.9788e+06),
    3: (-82.633, -6.5581e-01, -5.4204e+00, 5.7157e+01, -7.1325e+02, 6.9161e+03, -4.388e+04, 1.6657e+05, -3.4547e+05, 3.0535e+05),
    4: (-11.598, -3.1158e-01, 4.2949e+00, -1.6678e+02, 2.4203e+03, -1.9628e+04, 9.7642e+04, -3.0094e+05, 5.2856e+05, -3.9997e+05),
    5: (-19.785, -8.634e-01, 1.2646e+01, -1.9232e+02, 1.8617e+03, -1.06e+04, 3.6668e+04, -7.7185e+04, 9.1483e+04, -4.6693e+04),
    6: (50.642, 1.3503e+00, -1.8828e+01, 1.2117e+02, -5.279e+02, 1.4647e+03, -2.2371e+03, 7.5695e+02, 2.447e+03, -2.3856e+03),
    7: (0.8875, -5.2454e-01, 2.5693e+00, -2.0056e+01, 9.3775e+01, -2.7371e+02, 5.0963e+02, -5.9204e+02, 3.9046e+02, -1.1145e+02),
    8: (-0.14141, 7.4977e-02, 9.9832e-01, 1.4332e+00, -1.4234e+01, 3.6788e+01, -1.8344e+01, -7.5018e+01, 1.2483e+02, -5.6864e+01),
    9: (-3.1122, -1.0225e+00, 4.3285e+00, -2.1658e+01, 7.7327e+01, -1.8444e+02, 2.8764e+02, -2.8113e+02, 1.5653e+02, -3.7734e+01),
    10: (-70.421, 5.6951e-01, -2.0639e+00, 3.9159e+00, -4.9961e+00, 4.2979e+00, -2.4285e+00, 8.5191e-01, -1.6626e-01, 1.3691e-02),
    11: (-7.4869, 1.2731e-01, -5.299e-01, 7.8289e-01, -7.0998e-01, 4.1746e-01, -1.588e-01, 3.7538e-02, -5.0006e-03, 2.8651e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11668900B2/embodiment-2")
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
