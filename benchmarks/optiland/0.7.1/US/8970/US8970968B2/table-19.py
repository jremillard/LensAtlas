"""US8970968B2/table-19: camera lens, 8 elements, 8.5 mm, f/1.9. Optiland 0.7.1.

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
HALF_FIELD = 30.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (104.823, 0.8, (1.6516, 58.4)),  # 1
    (6.09, 3.259, None),
    (-17.678, 0.8, (1.59551, 39.2)),
    (8.839, 2.591, (1.883, 40.8)),
    (-23.146, 0.1, None),  # 5
    (9.315, 2.577, (1.8042, 46.5)),
    (-14.474, 0.8, (1.62004, 36.3)),
    (95.055, 1.552, None),
    (INF, 1.8, None),  # 9: stop
    (-8.124, 0.8, (1.76182, 26.6)),  # 10
    (6.147, 3.097, (1.6516, 58.4)),
    (-14.373, 1.271, None),
    (17.877, 2.017, (1.883, 40.8)),
    (-23.315, 5.837, None),
    (INF, 0.55, (1.5168, 64.2)),  # 15
    (INF, 0.62, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.529305, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.232e-04, 1.714e-05, 2.565e-08),
    13: (0.0, -2.522e-04, 2.475e-06, 6.534e-08),
    14: (0.0, -1.42e-04, -3.601e-06, 1.56e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8970968B2/table-19")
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
