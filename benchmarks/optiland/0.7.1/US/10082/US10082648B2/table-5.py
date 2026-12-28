"""US10082648B2/table-5: wide-angle lens, 6 elements, 6.26 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.26 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.91, 4.123, (1.58313, 59.5)),  # 1
    (2.86, 3.109, None),
    (-11.725, 3.5, (1.8208, 42.7)),
    (-7.355, -0.425, None),
    (INF, 2.951, None),  # 5: stop
    (17.159, 2.352, (1.55032, 75.5)),
    (-19.003, 1.61, None),
    (75.691, 1.0, (1.92119, 24)),
    (6.818, 3.602, (1.7725, 49.6)),
    (-16.803, 0.307, None),  # 10
    (6.239, 2.48, (1.55332, 71.7)),
    (8.264, 3.16, None),
    (INF, 1.9, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -7.68189e-04, -2.77245e-05, 9.23786e-07, -7.66657e-09),
    2: (-1.0, -1.49875e-03, -8.09204e-05, 1.7264e-07, 5.18399e-07),
    3: (-1.0, -1.72566e-03, -1.07195e-04, 2.37421e-06, -3.39708e-07),
    4: (-1.0, -8.83476e-04, -7.55926e-06, -2.28436e-06, 1.33515e-07),
    11: (0.0, -4.13067e-04, 2.47787e-05, -1.66662e-06, 3.17848e-08),
    12: (0.0, -8.9109e-04, 5.73049e-05, -3.97714e-06, 9.353e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-5")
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
