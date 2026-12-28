"""US8896941B2/table-8: camera lens, 5 elements, 23.65 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 23.65 / 2.88
HALF_FIELD = 31.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.6173, 1.49, (1.6779, 54.89)),  # 1
    (8.312, 1.08, None),
    (11.6554, 3.07, (1.883, 40.76)),
    (38.7445, 1.16, None),
    (INF, 2.32, None),  # 5
    (INF, 3.0702, None),  # 6: stop
    (INF, 1.66, None),
    (-8.4037, 1.49, (1.8081, 22.76)),
    (-24.2702, 4.48, (1.755, 52.32)),
    (-10.6126, 0.33, None),  # 10
    (39.031, 4.48, (1.58913, 61.16)),
    (-35.5806, 16.8854, None),
    (INF, 1.66, (1.51633, 64.14)),
    (INF, 2.49, None),
    (INF, 3.1, (1.51633, 64.14)),  # 15
    (INF, 0.66, None),
    (INF, 1.16, (1.51633, 64.14)),
    (INF, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8723, 1.0621e-04, 4.4647e-07, 3.3097e-09, 2.8274e-11),
    12: (-6.6807, 1.464e-05, -5.4585e-09, 6.7083e-10, -3.8102e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-8")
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
