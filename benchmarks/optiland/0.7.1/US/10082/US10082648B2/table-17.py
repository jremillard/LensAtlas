"""US10082648B2/table-17: wide-angle lens, 8 elements, 6.26 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 6.26 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.26, 4.07, (1.58313, 59.5)),  # 1
    (3.081, 3.579, None),
    (-10.417, 2.36, (1.91082, 35.3)),
    (-9.252, 0.571, None),
    (-5.782, 2.066, (1.55032, 75.5)),  # 5
    (-8.688, 0.05, None),
    (53.769, 3.0, (1.55032, 75.5)),
    (-9.907, 0.85, None),
    (INF, 4.441, None),  # 9: stop
    (10.713, 4.792, (1.55032, 75.5)),  # 10
    (-16.979, 0.165, None),
    (-15.718, 1.0, (1.84666, 23.8)),
    (13.53, 3.449, (1.7725, 49.6)),
    (-51.443, 0.1, None),
    (8.178, 2.43, (1.7725, 49.6)),  # 15
    (18.668, 3.046, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -5.72301e-04, -1.7882e-05, 4.64073e-07, -3.1669e-09),
    2: (-1.0, -3.69277e-04, -5.68434e-05, 2.03815e-06, 1.39353e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-17")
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
