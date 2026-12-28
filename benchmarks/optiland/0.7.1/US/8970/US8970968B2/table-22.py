"""US8970968B2/table-22: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 8.5 / 1.9
HALF_FIELD = 30.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.952, 0.8, (1.6968, 55.5)),  # 1
    (6.34, 2.841, None),
    (-17.785, 0.8, (1.59551, 39.2)),
    (10.006, 5.45, (1.883, 40.8)),
    (-24.662, 0.1, None),  # 5
    (8.651, 3.127, (1.7725, 49.6)),
    (-14.882, 0.8, (1.59551, 39.2)),
    (247.553, 1.222, None),
    (INF, 1.8, None),  # 9: stop
    (-9.067, 0.936, (1.76182, 26.6)),  # 10
    (5.614, 3.526, (1.75501, 51.2)),
    (-54.579, 1.39, None),
    (14.11, 2.126, (1.8061, 40.7)),
    (-27.416, 4.985, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 0.62, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.529094, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.843e-04, 2.922e-05, -3.328e-07),
    13: (0.0, -3.866e-04, 7.369e-06, 8.788e-08),
    14: (0.0, -1.519e-04, -5.426e-06, 3.112e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-22")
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
