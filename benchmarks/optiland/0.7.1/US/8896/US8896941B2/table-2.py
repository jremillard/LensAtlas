"""US8896941B2/table-2: camera lens, 7 elements, 36 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 36 / 1.85
HALF_FIELD = 22.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (424.2496, 1.4, (1.51633, 64.15)),  # 1
    (23.2189, 5.29, None),
    (26.1583, 5.92, (1.72916, 54.68)),
    (-273.1932, 0.1, None),
    (14.9149, 2.48, (1.7725, 49.6)),  # 5
    (12.3301, 7.58, None),
    (INF, 10.4271, None),  # 7: stop
    (-15.0479, 3.0, (1.84666, 23.78)),
    (-274.2622, 0.24, None),
    (-155.0749, 6.0, (1.7725, 49.6)),  # 10
    (-22.0079, 0.1, None),
    (164.5291, 0.1, (1.55389, 38.09)),
    (164.5291, 4.87, (1.804, 46.58)),
    (-31.2668, 37.0, None),
    (INF, 1.5, (1.51633, 64.15)),  # 15
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (1.0, -7.087e-06, 8.6197e-10, 1.4544e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-2")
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
