"""US11493730B2/example-2: camera lens, 13 elements, 35 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 35 / 1.8
HALF_FIELD = 31.72

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.196, 1.8, (1.59522, 67.7)),  # 1
    (22.598, 6.79, None),
    (36.936, 7.0, (1.71736, 29.5)),
    (-105.598, 0.1, None),
    (-163.462, 1.5, (1.58913, 61.1)),  # 5
    (41.804, 10.04, None),
    (-25.042, 1.2, (1.74, 28.3)),
    (41.533, 4.77, (2.001, 29.1)),
    (-37.002, 0.1, None),
    (-2564.103, 1.2, (1.84666, 23.8)),  # 10
    (25.094, 5.41, (1.60311, 60.6)),
    (-53.469, 1.63, None),
    (INF, 10.73, None),  # 13: stop
    (35.224, 8.0, (1.7725, 49.6)),
    (-156.614, 0.5, None),  # 15
    (-181.956, 4.62, (1.58144, 40.8)),
    (26.518, 2.18, None),
    (43.683, 4.34, (2.001, 29.1)),
    (-96.021, 0.1, None),
    (100.263, 1.2, (1.78472, 25.7)),  # 20
    (31.346, 0.49, None),
    (35.404, 3.55, (1.43875, 94.7)),
    (424.174, 6.23, None),
    (-42.973, 1.5, (1.854, 40.4)),
    (-231.103, 15.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 4.0632e-06, 5.9288e-09, 2.10954e-11),
    24: (0.0, -1.10703e-05, -6.10583e-09, -8.7289e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493730B2/example-2")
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
