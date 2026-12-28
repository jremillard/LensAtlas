"""US8767307B2/table-2: wide-angle lens, 4 elements, 1 mm, f/7.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 10.5305
STOP = 1
EPD = 1 / 7.12
HALF_FIELD = 66.2

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.059, None),  # 1: stop
    (-0.7943, 0.1053, (1.93429, 18.9)),
    (0.8644, 0.3121, (1.73234, 54.68)),
    (-0.5534, 0.0211, None),
    (-3.7589, 0.4001, (1.73234, 54.68)),  # 5
    (-1.0547, 0.0246, None),
    (2.1599, 0.2106, (1.53336, 56)),
    (2.0675, 0.8497, None),
    (INF, 0.4212, (1.51825, 64.14)),
    (INF, 0.0702, None),  # 10
    (INF, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.4885, 5.7879e-01, -3.2845e-01, 0.0),
    6: (0.2599, -4.6661e-01, 9.5445e-02, -4.5977e-01),
    7: (-0.1186, 5.8487e-02, -8.0494e-02, 1.4847e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-2")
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
