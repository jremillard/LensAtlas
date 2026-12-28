"""US7280283B1/example-5: camera lens, 7 elements, 1 mm, f/7.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 14.9395
STOP = 9
EPD = 1 / 7.92
HALF_FIELD = 34.508

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2988, (1.7682, 71.79)),  # 1
    (INF, 0.2134, None),
    (4.542, 0.1921, (1.883, 40.76)),
    (0.8204, 0.1921, None),
    (INF, 0.7022, (1.883, 40.76)),  # 5
    (INF, 0.493, (1.883, 40.76)),
    (INF, 0.8537, (1.883, 40.76)),
    (INF, 0.5122, (1.883, 40.76)),
    (INF, 0.0128, None),  # 9: stop
    (INF, 0.4695, (1.72916, 54.68)),  # 10
    (-1.7253, 0.2988, None),
    (1.6404, 0.5976, (1.883, 40.76)),
    (INF, 0.2134, None),
    (-1.5832, 0.6701, (1.7552, 27.51)),
    (1.5832, 0.1067, None),  # 15
    (INF, 0.5976, (1.883, 40.76)),
    (-1.6404, 0.0427, None),
    (2.4889, 0.2134, (1.84666, 23.78)),
    (1.0321, 0.636, (1.48749, 70.23)),
    (-2.8462, 0.222, None),  # 20
    (INF, 0.6829, (1.514, 75)),
    (INF, 0.0085, (1.51, 63)),
    (INF, 0.2134, (1.51633, 64.14)),
    (INF, 0.0128, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle, distance=INF):
    lens = Optic("US7280283B1/example-5")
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
