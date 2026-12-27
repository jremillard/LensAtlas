"""US8896941B2/table-3: camera lens, 7 elements, 36 mm, f/1.85. Optiland 0.7.1.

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
HALF_FIELD = 22.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (176.0137, 1.4, (1.58913, 61.18)),  # 1
    (27.3013, 9.07, None),
    (33.2143, 4.94, (1.7725, 49.61)),
    (-347.2568, 0.1, None),
    (18.6027, 4.45, (1.84666, 23.78)),  # 5
    (14.2382, 6.9, None),
    (INF, 11.9969, None),  # 7: stop
    (-14.5276, 1.1, (1.84666, 23.78)),
    (-77.231, 5.59, (1.7725, 49.61)),
    (-18.6999, 1.67, None),  # 10
    (172.813, 0.1, (1.55389, 38.09)),
    (172.813, 5.65, (1.804, 46.58)),
    (-34.0594, 37.0217, None),
    (INF, 1.5, (1.51633, 64.14)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -7.1412e-06, 2.6456e-09, 4.028e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-3")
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
