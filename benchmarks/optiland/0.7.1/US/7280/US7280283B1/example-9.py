"""US7280283B1/example-9: camera lens, 7 elements, 1 mm, f/8.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.8973
STOP = 6
EPD = 1 / 8.88
HALF_FIELD = 34.0185

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2979, (1.7682, 71.79)),  # 1
    (INF, 0.2128, None),
    (3.0953, 0.1915, (1.883, 40.76)),
    (0.9805, 0.1916, None),
    (INF, 2.38, (1.883, 40.76)),  # 5
    (INF, 0.0128, None),  # 6: stop
    (INF, 0.6385, (1.72916, 54.68)),
    (-1.8937, 0.2979, None),
    (2.0182, 0.4522, (1.7725, 49.6)),
    (INF, 0.2128, None),  # 10
    (-2.5538, 0.4256, (1.7552, 27.51)),
    (3.5902, 0.1787, None),
    (INF, 0.5472, (1.72916, 54.68)),
    (-1.3625, 0.0851, None),
    (3.3306, 0.6342, (1.51823, 58.9)),  # 15
    (-0.7834, 0.2128, (1.71736, 29.52)),
    (-5.2313, 0.1146, None),
    (INF, 0.681, (1.514, 75)),
    (INF, 0.0085, (1.51, 63)),
    (INF, 0.2128, (1.51633, 64.14)),  # 20
    (INF, 0.0128, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US7280283B1/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
