"""US8767307B2/table-10: wide-angle lens, 5 elements, 1 mm, f/7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 9.7064
STOP = 1
EPD = 1 / 7.13
HALF_FIELD = 59.7

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.0162, None),  # 1: stop
    (INF, 0.5824, (1.77621, 49.6)),
    (-1.0505, 0.0194, None),
    (-2.4612, 0.2588, (1.69417, 31.07)),
    (-1.9696, 0.0194, None),  # 5
    (5.0054, 0.1294, (1.93429, 18.9)),
    (1.5479, 0.7026, (1.73234, 54.68)),
    (-1.0435, 0.0194, None),
    (-1.8151, 0.2135, (1.53336, 56)),
    (3.4045, 0.1132, None),  # 10
    (INF, 0.3883, (1.51825, 64.14)),
    (INF, 0.0647, None),
    (INF, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-101.6619, -3.5827e-03, 8.1097e-01, -2.2443e-01),
    9: (-4.6873, 5.2855e-01, -7.2987e-01, 5.351e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-10")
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
