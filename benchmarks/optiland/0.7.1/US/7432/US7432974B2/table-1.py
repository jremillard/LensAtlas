"""US7432974B2/table-1: camera lens, 5 elements, 5.55 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.55 / 2.88
HALF_FIELD = 32.2

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (13.9598, 2.42, (1.84666, 23.78)),  # 1
    (56.3701, 0.27, None),
    (7.6185, 0.87, (1.48749, 70.21)),
    (2.4917, 3.3154, None),
    (INF, 1.0735, None),  # 5: stop
    (-8.2879, 0.8, (1.84666, 23.78)),
    (10.5, 3.79, (1.72916, 54.68)),
    (-5.2842, 0.15, None),
    (9.8776, 3.37, (1.56384, 60.67)),
    (-13.3796, 2.71, None),  # 10
    (INF, 2.32, (1.51633, 64.14)),
    (INF, 1.6, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 1.0048, None),
    (INF, 0.000238, 1.89419),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -3.693e-04, 7.0898e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7432974B2/table-1")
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
    if isinstance(glass, tuple):
        glass = AbbeMaterial(*glass, model="buchdahl")
    elif glass:
        glass = IdealMaterial(glass)
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=glass or "air",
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
