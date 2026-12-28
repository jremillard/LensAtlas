"""US8767307B2/table-6: wide-angle lens, 5 elements, 1 mm, f/7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 10.7407
STOP = 3
EPD = 1 / 7.1
HALF_FIELD = 81.0

ROWS = [  # radius, thickness, (index, Abbe number) at the e line
    (INF, 0.2864, (1.51825, 64.14)),  # 1
    (INF, 0.0, None),
    (INF, 0.0251, None),  # 3: stop
    (-0.5647, 0.4382, (1.53336, 56)),
    (-0.5087, 0.0215, None),  # 5
    (-8.536, 0.5384, (1.53336, 56)),
    (-2.6765, 0.0215, None),
    (1.9649, 0.1432, (1.93429, 18.9)),
    (1.2552, 0.9619, (1.73234, 54.68)),
    (-3.7653, 0.0215, None),  # 10
    (3.0262, 0.1432, (1.53336, 56)),
    (2.0404, 0.2688, None),
    (INF, 0.2864, (1.51825, 64.14)),
    (INF, 0.0716, None),
    (INF, 0.0, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.573, 3.4135e-01, -1.6667e-01, 0.0),
    7: (0.3236, -5.6866e-01, 2.9915e-01, -2.9358e-01),
    11: (-0.7326, -1.2124e-01, -5.2156e-02, 4.9143e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US8767307B2/table-6")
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
