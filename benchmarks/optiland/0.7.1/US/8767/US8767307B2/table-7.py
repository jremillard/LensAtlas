"""US8767307B2/table-7: wide-angle lens, 5 elements, 1 mm, f/7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 10.8206
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 67.3

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.2885, (1.51825, 64.14)),  # 1
    (INF, 0.0, None),
    (INF, 0.0606, None),  # 3: stop
    (-0.6889, 0.4743, (1.53336, 56)),
    (-0.5236, 0.0216, None),  # 5
    (-5.0892, 0.5172, (1.53336, 56)),
    (-1.5171, 0.0216, None),
    (15.8237, 0.6654, (1.73234, 54.68)),
    (-1.1797, 0.1443, (1.93429, 18.9)),
    (-1.8042, 0.0216, None),  # 10
    (7.1895, 0.3607, (1.53336, 56)),
    (2.4561, 0.1918, None),
    (INF, 0.4328, (1.51825, 64.14)),
    (INF, 0.0721, None),
    (INF, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.5602, 8.2684e-01, -8.8005e-01, 0.0),
    7: (0.3086, -6.0835e-01, 3.5648e-01, -4.1914e-01),
    11: (-0.8426, -3.214e-02, -2.8034e-02, 9.1159e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-7")
    lens.surfaces.add(index=0, thickness=distance)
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
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
