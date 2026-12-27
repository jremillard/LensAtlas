"""US9958653B2/example-7: camera lens, 12 elements, 17.53 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 17.53 / 1.29
HALF_FIELD = 35.245

ROWS = [  # radius, thickness, (index, Abbe number)
    (5148.256, 1.5, (1.48749, 70.23)),  # 1
    (18.807, 6.39, None),
    (42.326, 3.23, (1.84666, 23.78)),
    (346.117, 0.4, None),
    (24.689, 3.11, (2.001, 29.13)),  # 5
    (55.765, 1.0, (1.6668, 33.05)),
    (14.112, 8.98, None),
    (-15.886, 1.2, (1.69895, 30.13)),
    (31.567, 7.04, (1.497, 81.61)),
    (-20.543, 1.4, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (87.111, 5.41, (2.001, 29.13)),
    (-35.861, 0.4, None),
    (35.014, 6.91, (1.64, 60.08)),
    (-28.217, 1.2, (1.84666, 23.78)),  # 15
    (127.412, 2.1, None),
    (61.8, 1.2, (1.6968, 55.53)),
    (22.454, 7.85, None),
    (41.243, 6.36, (1.497, 81.61)),
    (-18.974, 0.4, None),  # 20
    (27.365, 2.0, (1.84666, 23.78)),
    (22.95, 13.74, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.77095e-06, -3.61202e-08, 8.79759e-11, -5.37766e-13),
    17: (0.0, 7.47784e-06, -1.60739e-07, 3.61719e-10, 0.0),
    18: (0.0, 2.12764e-05, -1.70569e-07, 1.89648e-10, 4.41707e-13),
    20: (0.0, 3.68441e-05, -4.88703e-08, 2.31428e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-7")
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
