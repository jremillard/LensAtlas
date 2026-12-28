"""US8704937B2/example-9: miniature camera lens, 4 elements, 2.488 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.488 / 2.8
HALF_FIELD = 44.437

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.066, None),  # 1: stop
    (2.593, 0.721, (1.5447, 56.15)),
    (-1.516, 0.335, None),
    (-0.688, 0.413, (1.63469, 23.87)),
    (-1.746, 0.05, None),  # 5
    (4.054, 0.569, (1.5447, 56.15)),
    (-1.665, 0.052, None),
    (1.129, 0.39, (1.5447, 56.15)),
    (0.663, 1.102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-26.167, -1.3843e-02, 6.6185e-02, -2.2487e+00, 3.3092e+00, 0.0, 0.0),
    3: (1.3404, -1.2825e-01, -2.7582e-01, 1.0503e+00, -1.1451e+00, 0.0, 0.0),
    4: (-3.5347, -6.1618e-01, 1.4182e+00, -1.7818e-01, -1.3677e+00, 8.3358e-01, 0.0),
    5: (-3.8318, -6.7111e-02, 2.7159e-01, -4.4531e-03, -7.2669e-02, 2.4874e-02, 0.0),
    6: (4.2126, -1.4113e-01, 3.6733e-01, -4.6435e-01, 2.6402e-01, -6.1567e-02, 0.0),
    7: (-1.422, 3.6606e-02, 3.4651e-01, -3.8031e-01, 1.6704e-01, -2.7598e-02, 0.0),
    8: (-9.3481, -2.1989e-01, 4.6513e-02, 4.3422e-02, -3.1836e-02, 9.4895e-03, -1.1218e-03),
    9: (-3.3563, -2.1162e-01, 1.179e-01, -4.7528e-02, 1.2668e-02, -2.0994e-03, 1.6122e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8704937B2/example-9")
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
