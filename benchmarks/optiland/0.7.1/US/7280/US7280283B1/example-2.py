"""US7280283B1/example-2: 7-element endoscope objective, finite object. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
OBJECT_DISTANCE = 14.9395

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2988, (1.7682, 71.79)),
    (INF, 0.2134, None),
    (4.542, 0.1921, (1.883, 40.76)),
    (0.8204, 0.1921, None),
    (INF, 2.561, (1.883, 40.76)),
    (INF, 0.0128, None),  # stop
    (INF, 0.4695, (1.72916, 54.68)),
    (-1.7253, 0.2988, None),
    (1.6404, 0.5976, (1.883, 40.76)),
    (INF, 0.2134, None),
    (-1.5832, 0.6701, (1.7552, 27.51)),
    (1.5832, 0.1067, None),
    (INF, 0.5976, (1.883, 40.76)),
    (-1.6404, 0.0427, None),
    (2.4889, 0.2134, (1.84666, 23.78)),
    (1.0321, 0.636, (1.48749, 70.23)),
    (-2.8462, 0.222, None),
    (INF, 0.6829, (1.514, 75)),
    (INF, 0.0085, (1.51, 63)),
    (INF, 0.2134, (1.51633, 64.14)),
    (INF, 0.0128, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7280283B1/example-2")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 6,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 1 / 7.92)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=34.508)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
