"""US9939610B2/embodiment-4: wide-angle lens, 5 elements, 1.963 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.963 / 2.04
HALF_FIELD = 72.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.6, (1.5168, 64.2)),  # 1
    (3.6912, 0.83, None),
    (3.5217, 0.7, (1.5336, 56.2)),
    (1.3395, 1.7089, None),
    (33.8642, 1.5269, (2.1478, 17.3)),  # 5
    (-8.2246, 0.05, None),
    (INF, 0.1, None),  # 7: stop
    (3.2462, 0.7, (1.6345, 23.9)),
    (0.8136, 2.467, (1.5336, 56.2)),
    (-2.2971, 3.161, None),  # 10
    (INF, 0.3, (1.5168, 64.1)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.14487, -8.6724e-03, -8.49187e-04, 7.91269e-05, 0.0, 0.0),
    4: (-0.629566, -7.68335e-03, -2.76426e-03, -1.23578e-03, 0.0, 0.0),
    8: (-4.59735, -6.00827e-03, 7.30991e-03, -6.11575e-03, 2.07527e-03, 0.0),
    9: (-0.814371, -1.00995e-01, -4.57734e-02, 5.14734e-02, -2.69037e-02, 5.08193e-03),
    10: (-3.36131, -1.50857e-02, 1.89832e-03, 4.32143e-04, 1.2288e-05, -4.31757e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939610B2/embodiment-4")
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
