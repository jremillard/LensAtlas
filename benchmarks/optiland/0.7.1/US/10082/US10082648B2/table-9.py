"""US10082648B2/table-9: wide-angle lens, 6 elements, 6.32 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.32 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.646, 4.13, (1.58313, 59.5)),  # 1
    (2.816, 3.19, None),
    (-11.666, 2.8, (1.8208, 42.7)),
    (-6.72, -0.45, None),
    (INF, 4.69, None),  # 5: stop
    (28.126, 2.77, (1.55032, 75.5)),
    (-12.429, 0.05, None),
    (87.122, 1.0, (1.84666, 23.8)),
    (7.147, 3.87, (1.7725, 49.6)),
    (-24.305, 0.1, None),  # 10
    (6.397, 2.48, (1.55332, 71.7)),
    (8.146, 1.5, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 1.815, None),
    (INF, 0.4, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -7.7245e-04, -2.8814e-05, 9.3739e-07, -7.6441e-09),
    2: (-1.0, -1.6146e-03, -1.104e-04, 5.2617e-06, 1.581e-07),
    3: (-1.0, -2.0486e-03, -1.2186e-04, 1.1211e-06, -5.1689e-07),
    4: (-1.0, -1.1489e-03, -1.7589e-05, -3.1246e-06, 1.6193e-07),
    11: (0.0, -3.5596e-04, 2.601e-05, -1.4268e-06, 2.2585e-08),
    12: (0.0, -9.0181e-04, 6.9375e-05, -4.0724e-06, 7.9856e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-9")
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
