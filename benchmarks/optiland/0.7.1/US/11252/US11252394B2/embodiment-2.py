"""US11252394B2/embodiment-2: ten-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, (index, Abbe number) or None
    (24.253, 1.75, (1.95375, 32.3)),
    (8.333, 7.72, None),
    (16.867, 0.95, (1.841, 43.2)),
    (6.574, 2.66, None),
    (-63.543, 1.0, (1.8475, 43.0)),
    (16.412, 0.07, None),
    (9.874, 1.56, (1.92286, 18.9)),
    (14.686, 5.29, None),
    (INF, 8.0, (1.883, 40.8)),
    (-33.333, 8.26, None),
    (INF, 2.0, None),
    (20.0, 8.0, (1.51633, 64.1)),
    (INF, 7.9, None),
    (21.772, 2.26, (1.43875, 94.9)),
    (-32.397, 1.0, None),
    (-27.028, 2.62, (1.456, 90.9)),
    (-9.753, 0.66, None),
    (-8.981, 1.2, (1.963, 24.1)),
    (-18.86, 0.5, None),
    (17.051, 3.5, (1.43875, 94.7)),
    (-24.348, 14.73, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11252394B2/embodiment-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 11,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 3.25 / 2.8)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=79.1)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
