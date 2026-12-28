"""US8767307B2/table-8: wide-angle lens, 5 elements, 1 mm, f/7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 9.1117
STOP = 1
EPD = 1 / 7.1
HALF_FIELD = 62.6

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.0486, None),  # 1: stop
    (-0.5113, 0.3505, (1.53336, 56)),
    (-0.4118, 0.0182, None),
    (-6.4926, 0.4172, (1.53336, 56)),
    (9.6467, 0.0182, None),  # 5
    (1.455, 0.1215, (1.93429, 18.9)),
    (1.0228, 0.9176, (1.73234, 54.68)),
    (-3.4882, 0.0182, None),
    (2.9102, 0.2005, (1.53336, 56)),
    (1.8246, 0.1994, None),  # 10
    (INF, 0.3645, (1.51825, 64.14)),
    (INF, 0.0607, None),
    (INF, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.7823, 3.2237e-01, 7.0227e+00, 0.0),
    5: (-18.6012, -7.9835e-01, 8.6197e-01, -1.131e+00),
    9: (-0.5374, 8.0527e-02, 1.3508e-01, -6.2436e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-8")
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
