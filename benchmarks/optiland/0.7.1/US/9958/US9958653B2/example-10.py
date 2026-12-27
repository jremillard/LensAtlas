"""US9958653B2/example-10: camera lens, 14 elements, 17.27 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 17.27 / 1.29
HALF_FIELD = 36.465

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.574, 1.5, (1.48749, 70.23)),  # 1
    (15.584, 8.5, None),
    (-659.095, 1.2, (1.497, 81.61)),
    (25.626, 1.71, None),
    (29.244, 6.27, (2.00069, 25.46)),  # 5
    (-34.706, 1.2, (1.58144, 40.75)),
    (23.314, 4.79, None),
    (-26.565, 1.2, (1.85478, 24.8)),
    (25.266, 6.29, (1.6968, 55.53)),
    (-35.206, 0.2, None),  # 10
    (61.09, 4.37, (1.72916, 54.68)),
    (-42.527, 0.2, None),
    (49.281, 5.0, (1.6968, 55.53)),
    (-104.266, 1.5, (1.85478, 24.8)),
    (-156.094, 0.6, None),  # 15
    (INF, 3.4, None),  # 16: stop
    (113.215, 1.2, (1.854, 40.39)),
    (24.921, 9.08, None),
    (67.113, 3.7, (1.72916, 54.68)),
    (-45.208, 0.2, None),  # 20
    (29.445, 4.61, (2.001, 29.13)),
    (-60.934, 1.2, (1.85478, 24.8)),
    (19.276, 1.83, None),
    (37.289, 2.7, (1.72916, 54.68)),
    (2981.268, 11.34, None),  # 25
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.71558e-05, -1.08272e-08, -3.91577e-11),
    4: (0.0, -2.61471e-06, -3.46749e-08, 1.55161e-11),
    17: (0.0, -6.0099e-06, 5.45326e-09, 0.0),
    18: (0.0, -1.4504e-09, 6.67983e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-10")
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
