"""US8767307B2/table-4: wide-angle lens, 5 elements, 1 mm, f/7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 10.3535
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 65.9

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.2071, (1.51825, 64.14)),  # 1
    (INF, 0.0, None),
    (INF, 0.058, None),  # 3: stop
    (-0.7128, 0.1035, (1.93429, 18.9)),
    (0.9212, 0.4097, (1.73234, 54.68)),  # 5
    (-0.5335, 0.0207, None),
    (-11.873, 0.4086, (1.53336, 56)),
    (-1.76, 0.0242, None),
    (-13.2586, 0.3382, (1.73234, 54.68)),
    (-2.2819, 0.0207, None),  # 10
    (3.6636, 0.2761, (1.53336, 56)),
    (2.0883, 0.6897, None),
    (INF, 0.4141, (1.51825, 64.14)),
    (INF, 0.069, None),
    (INF, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.4108, 4.7734e-01, -1.2498e+00, 0.0),
    8: (0.2745, -5.539e-01, 3.3596e-01, -3.9294e-01),
    11: (0.0838, 1.1642e-01, -1.6562e-01, 1.1267e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-4")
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
