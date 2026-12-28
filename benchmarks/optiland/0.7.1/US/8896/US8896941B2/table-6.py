"""US8896941B2/table-6: camera lens, 5 elements, 23.65 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 23.65 / 2.92
HALF_FIELD = 31.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.5132, 1.49, (1.6779, 54.89)),  # 1
    (7.9969, 0.75, None),
    (9.8164, 3.07, (1.816, 46.62)),
    (26.4969, 0.58, None),
    (INF, 3.23, None),  # 5
    (INF, 2.6794, None),  # 6: stop
    (INF, 2.65, None),
    (-7.7711, 1.49, (1.8081, 22.76)),
    (-30.7203, 5.04, (1.816, 46.62)),
    (-11.2008, 0.33, None),  # 10
    (32.356, 5.14, (1.6691, 55.42)),
    (-46.7559, 13.397, None),
    (INF, 1.66, (1.51633, 64.14)),
    (INF, 2.49, None),
    (INF, 3.1, (1.51633, 64.14)),  # 15
    (INF, 0.66, None),
    (INF, 1.16, (1.51633, 64.14)),
    (INF, 0.83, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.2502, 7.1979e-04, -8.7714e-06, 1.8061e-07, -1.6854e-09),
    12: (2.4098, 3.2772e-05, -2.7331e-08, 1.4554e-10, -6.2922e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-6")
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
