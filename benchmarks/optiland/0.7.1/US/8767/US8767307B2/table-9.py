"""US8767307B2/table-9: wide-angle lens, 5 elements, 1 mm, f/7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 8.9635
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 65.0

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (INF, 0.239, (1.51825, 64.14)),  # 1
    (INF, 0.0, None),
    (INF, 0.0478, None),  # 3: stop
    (-0.6162, 0.3537, (1.53336, 56)),
    (-0.3468, 0.0179, None),  # 5
    (-1.8782, 0.3257, (1.53336, 56)),
    (21.765, 0.0179, None),
    (1.7277, 0.1195, (1.93429, 18.9)),
    (1.056, 0.7833, (1.73234, 54.68)),
    (-2.5053, 0.0179, None),  # 10
    (-5.0382, 0.1972, (1.53336, 56)),
    (2.0594, 0.1733, None),
    (INF, 0.3585, (1.51825, 64.14)),
    (INF, 0.0598, None),
    (INF, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.4851, -5.9706e-01, 3.8918e+00, 0.0),
    7: (-114.7633, -1.0752e+00, 1.0417e+00, -2.3817e+00),
    11: (-4.6981, 1.0055e+00, -1.1993e+00, 2.7826e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-9")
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
