"""US8767307B2/embodiment-1: five-element endoscope wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
E = 0.546074
HALF_FIELD = 66.5
EPD = 1 / 7.1

ROWS = [  # radius, thickness, (ne, Ve)
    (INF, 0.0588, None),
    (-0.8303, 0.4203, (1.73234, 54.68)),
    (-0.3175, 0.1051, (1.93429, 18.9)),
    (-0.5661, 0.021, None),
    (-2.9598, 0.5293, (1.53336, 56)),
    (-1.492, 0.021, None),
    (-11.9054, 0.4069, (1.73234, 54.68)),
    (-2.0416, 0.021, None),
    (1.6084, 0.3502, (1.53336, 56)),
    (1.146, 0.4678, None),
    (INF, 0.4202, (1.51825, 64.14)),
    (INF, 0.07, None),
    (INF, -0.098499, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8767307B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 1,
        material=AbbeMaterialE(*glass) if glass else "air",
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(E, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2()), "ih": abs(value(lens.trace_generic(0, 1, 0, 0, E).y))}
print(json.dumps(out))
