"""US7432974B2/table-3: camera lens, 6 elements, 4.418 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.418 / 2.4
HALF_FIELD = 40.45

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (13.255, 0.9, (1.60311, 60.64)),  # 1
    (7.0317, 1.0, None),
    (12.0, 0.8, (1.56384, 60.67)),
    (4.9103, 4.6372, None),
    (7.9159, 1.1424, (1.84666, 23.78)),  # 5
    (INF, 0.5, None),
    (INF, 1.8751, None),  # 7: stop
    (-3.7652, 1.0, (1.80518, 25.42)),
    (8.7546, 2.1667, (1.72916, 54.68)),
    (-4.8805, 0.15, None),  # 10
    (10.0186, 2.2298, (1.56384, 60.67)),
    (-8.4667, 2.3588, None),
    (INF, 1.9, (1.51633, 64.14)),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 1.2, None),  # 15
    (INF, 0.75, (1.48749, 70.23)),
    (INF, 1.22, None),
    (INF, -0.0, 1.61541),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.1698e-04, 6.1083e-05, -4.6332e-06, -1.4286e-07),
    11: (0.0, -1.0432e-03, -2.9351e-05, 4.2352e-06, -1.8071e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7432974B2/table-3")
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
