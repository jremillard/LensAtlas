"""US12529871B2/table-1: seven-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

ROWS = [  # radius, thickness, glass, K, A4 to A12
    (20.993, 1.001, (1.88, 39.2)),
    (5.416, 6.301, None),
    (-7.424, 4.734, (1.72, 43.7)),
    (-11.175, 0.084, None),
    (19.938, 2.406, (1.9, 31.3)),
    (-60.003, 1.925, None),
    (INF, 1.522, None),
    (17.175, 3.094, (1.62, 63.4)),
    (-72.239, 0.101, None),
    (10.031, 2.468, (1.59, 68.5)),
    (-16.764, 0.69, (1.92, 18.9)),
    (10.443, 1.398, None),
    (12.017, 2.761, (1.81, 40.9), -6.78, 3.859e-04, -1.373e-05, 1.089e-06, -5.183e-08, 9.481e-10),
    (-42.544, 0.692, None, 21.696, 3.011e-04, -6.031e-06, 7.308e-07, -3.363e-08, 5.547e-10),
    (INF, 1.0, (1.52, 64.2)),
    (INF, 4.822, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12529871B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 7,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
# F-number not needed for the chief ray; the pupil size only sets the paraxial ray.
lens.set_aperture("EPD", 1.0)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=56.4)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
