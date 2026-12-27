"""US10782511B2/example-10: two-element endoscope objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 45.0
EPD = 0.265 / 3.79

PLATE = (1.51633, 64.14)

ROWS = [  # radius, thickness, glass, k
    (INF, 0.18, (1.7682, 71.79)),
    (0.25, 0.09, None),
    (INF, 0.01, None),
    (INF, 0.25, (1.521, 65.13)),
    (INF, 0.01, None),
    (INF, 0.02, None),
    (0.633, 0.37, (1.6779, 54.89)),
    (-0.3005, 0.2054, None, -1.8984),
    (INF, 0.3, PLATE),
    (INF, 0.3, PLATE),
    (INF, -0.036561, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10782511B2/example-10")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *conic) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 3,
        conic=conic[0] if conic else 0.0,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {
    "f": value(lens.paraxial.f2()),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
