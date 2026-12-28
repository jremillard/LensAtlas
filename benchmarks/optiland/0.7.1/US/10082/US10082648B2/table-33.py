"""US10082648B2/table-33: wide-angle lens, 6 elements, 6.28 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.28 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.725, 3.7, (1.58313, 59.5)),  # 1
    (2.401, 3.17, None),
    (-8.306, 2.96, (1.8208, 42.7)),
    (-7.524, -0.51, None),
    (INF, 4.51, None),  # 5: stop
    (24.34, 3.05, (1.55032, 75.5)),
    (-10.063, 0.1, None),
    (11.469, 3.45, (1.58913, 61.3)),
    (-11.469, 1.0, (1.84666, 23.8)),
    (27.671, 1.42, None),  # 10
    (7.931, 2.77, (1.55332, 71.7)),
    (765.0, 3.935, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -5.878e-04, -2.1924e-05, -1.0133e-06, 7.9301e-08, -1.6694e-09, 1.2239e-11),
    2: (-1.0, -1.8427e-05, -4.0068e-04, 6.3742e-05, -9.1011e-06, 8.3007e-07, -2.9446e-08),
    3: (-1.0, -1.306e-03, -9.4053e-05, 7.1625e-06, -4.5859e-07, -6.1625e-09, 0.0),
    4: (-1.0, -6.8363e-04, -6.9043e-06, -1.684e-06, 2.6085e-07, -1.3126e-08, 0.0),
    11: (0.0, -6.406e-05, 6.2909e-06, -8.9757e-08, -1.0643e-09, 0.0, 0.0),
    12: (0.0, -4.5495e-05, 2.6809e-05, -8.4677e-07, 6.2478e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-33")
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
