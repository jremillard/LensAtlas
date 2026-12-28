"""US10782511B2/example-10: two-element endoscope objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
OBJECT_DISTANCE = 20.0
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
    (INF, -0.033089, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(distance):
    lens = Optic("US10782511B2/example-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass, *conic) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 6,
            conic=conic[0] if conic else 0.0,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(OBJECT_DISTANCE).paraxial.f2())}

# The chief ray leaves the object at the half field angle. Optiland places the point of a near
# object with the paraxial entrance pupil, and the real chief ray from there has another angle.
# So the ray is traced with the object at infinity: at this angle only one ray meets the center
# of the stop.
lens = build(INF)
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
