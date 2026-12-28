"""US10082648B2/table-45: wide-angle lens, 6 elements, 6.61 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.61 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.5, 3.537, (1.58313, 59.5)),  # 1
    (2.572, 2.917, None),
    (-7.351, 2.821, (1.55332, 71.7)),
    (-6.5, -0.419, None),
    (INF, 3.199, None),  # 5: stop
    (20.209, 3.397, (1.59282, 68.6)),
    (-9.695, 0.1, None),
    (10.378, 3.815, (1.59282, 68.6)),
    (-10.378, 1.0, (1.92286, 20.9)),
    (587.159, 0.349, None),  # 10
    (16.685, 2.2, (1.55332, 71.7)),
    (224.469, 3.639, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    1: (-1.0, -1.93345e-04, -6.60222e-04, 0.0, -3.25902e-05, 0.0, -1.3879e-06, 0.0, 1.30847e-07, 0.0, -3.0064e-09, 0.0, 2.31405e-11),
    2: (-1.0, 0.0, -2.24645e-03, 0.0, 9.65534e-05, 0.0, -8.11262e-05, 0.0, 1.33573e-05, 0.0, -8.61099e-07, 0.0, 2.38868e-08),
    3: (-1.0, 0.0, -2.2062e-03, 0.0, -6.27326e-06, 0.0, 4.17157e-07, 0.0, 5.80187e-07, 0.0, -4.65725e-08, 0.0, 0.0),
    4: (-1.0, 0.0, -9.71837e-04, 0.0, 1.18419e-04, 0.0, -3.10838e-05, 0.0, 4.44148e-06, 0.0, -2.3708e-07, 0.0, 0.0),
    11: (0.0, 0.0, -5.74002e-04, 0.0, 6.78388e-05, 0.0, -2.25051e-06, 0.0, -1.01473e-08, 0.0, 1.55364e-09, 0.0, 0.0),
    12: (0.0, 0.0, -1.60217e-03, 0.0, 1.30989e-04, 0.0, -1.6697e-06, 0.0, -1.74956e-07, 0.0, 6.00202e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10082648B2/table-45")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
