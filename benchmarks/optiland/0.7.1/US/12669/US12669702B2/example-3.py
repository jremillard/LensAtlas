"""US12669702B2/example-3: camera lens, 12 elements, 48.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 48.5 / 1.45
HALF_FIELD = 24.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-57.015, 1.7, (1.85478, 24.8)),  # 1
    (87.168, 5.45, None),
    (117.013, 7.06, (1.90043, 37.4)),
    (-62.441, 2.07, None),
    (45.119, 4.86, (2.00069, 25.5)),  # 5
    (151.32, 0.95, None),
    (30.379, 7.86, (1.53775, 74.7)),
    (-16569.845, 1.4, (1.72047, 34.7)),
    (20.608, 7.27, None),
    (INF, 11.98, None),  # 10: stop
    (-27.131, 5.48, (1.53775, 74.7)),
    (-15.613, 1.0, (1.62004, 36.3)),
    (-435.824, 0.07, None),
    (77.464, 8.58, (1.59522, 67.7)),
    (-35.901, 0.15, None),  # 15
    (181.874, 4.79, (1.804, 46.5)),
    (-88.705, 3.99, None),
    (-163.432, 8.81, (1.95375, 32.3)),
    (-28.024, 1.4, (1.85478, 24.8)),
    (-80.143, 10.95, None),  # 20
    (-32.474, 1.4, (1.54814, 45.8)),
    (-118.962, 11.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.81642e-06, -1.42419e-08, 4.16156e-11, -1.1577e-13),
    17: (0.0, 9.43411e-07, -1.31177e-08, 3.85556e-11, -9.80429e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12669702B2/example-3")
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
