"""US8970968B2/table-4: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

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
    (-267.683, 0.8, (1.6968, 55.5)),  # 1
    (6.686, 2.574, None),
    (-20.119, 0.8, (1.59551, 39.2)),
    (9.84, 5.0, (1.883, 40.8)),
    (-22.603, 0.1, None),  # 5
    (8.746, 2.869, (1.7725, 49.6)),
    (-14.146, 0.8, (1.59551, 39.2)),
    (179.564, 1.23, None),
    (INF, 1.8, None),  # 9: stop
    (-9.165, 0.828, (1.76182, 26.6)),  # 10
    (5.895, 3.856, (1.75501, 51.2)),
    (-30.522, 1.6, None),
    (17.583, 1.964, (1.8061, 40.7)),
    (-25.872, 3.532, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 2.02, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.52944, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 3.741e-04, 2.196e-05, -1.959e-07),
    13: (0.0, -2.686e-04, 6.949e-06, 9.156e-08),
    14: (0.0, -1.532e-04, -1.453e-06, 2.549e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-4")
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
