"""US9958656B2/example-2: wide-angle lens, 17 elements, 6.12 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 6.12 / 2.88
HALF_FIELD = 61.215

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.634, 2.5, (1.72916, 54.68)),  # 1
    (24.5, 6.78, None),
    (20.723, 2.8, (1.497, 81.54)),
    (7.797, 11.49, None),
    (21.833, 1.5, (1.7432, 49.29)),  # 5
    (11.236, 9.01, None),
    (-26.226, 1.15, (1.6968, 55.53)),
    (36.386, 0.1, None),
    (33.087, 5.3, (1.90366, 31.32)),
    (-45.561, 20.36, None),  # 10
    (21.441, 0.7, (1.91082, 35.25)),
    (10.376, 4.52, (1.72047, 34.71)),
    (-411.361, 5.1, None),
    (INF, 1.1, None),  # 14: stop
    (27.062, 2.95, (1.43875, 94.93)),  # 15
    (-22.315, 1.79, None),
    (-37.733, 0.7, (2.00069, 25.46)),
    (164.295, 0.45, None),
    (-71.871, 2.61, (1.497, 81.54)),
    (-12.386, 0.21, None),  # 20
    (-13.127, 0.7, (1.91082, 35.25)),
    (-265.826, 4.15, None),
    (14.849, 2.36, (1.497, 81.54)),
    (40.527, 0.1, None),
    (17.708, 0.7, (1.91082, 35.25)),  # 25
    (10.257, 4.79, (1.43875, 94.93)),
    (-158.216, 0.72, None),
    (18.186, 4.47, (1.84666, 23.78)),
    (-26.928, 0.1, None),
    (-28.151, 0.7, (1.91082, 35.25)),  # 30
    (10.5, 4.01, (1.6935, 53.18)),
    (239.421, 14.82, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.598, -4.5081e-05, 4.11017e-09, 3.12183e-10, -7.26913e-13, 6.17099e-16),
    4: (-0.783, -1.72282e-05, -4.55398e-07, -2.39031e-09, 1.37566e-11, -2.54458e-14),
    5: (-0.374, -1.57511e-04, 1.64162e-07, 2.33326e-09, -9.2664e-12, 1.11652e-14),
    6: (-4.577, 1.53644e-04, -3.33764e-06, 4.53775e-08, -2.85248e-10, 8.14436e-13),
    32: (0.0, 1.14461e-04, 3.01737e-07, -3.58794e-09, 5.26034e-11, -4.61218e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-2")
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
