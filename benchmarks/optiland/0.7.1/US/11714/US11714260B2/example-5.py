"""US11714260B2/example-5: eleven-element wide-angle camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
FOCAL = 24.6
F_NUMBER = 1.85
HALF_FIELD = 41.3

ASPHERE_17 = (2.83931e-05, -5.17075e-08, 1.49551e-09, -1.23012e-11, 3.69169e-14)  # A4 to A12

ROWS = [  # radius, thickness, (index, Abbe number)
    (264.891, 1.57, (1.51742, 52.4)),
    (15.736, 14.57, None),
    (29.703, 3.45, (1.90366, 31.3)),
    (-1467.268, 0.16, None),
    (51.003, 5.35, (1.804, 46.5)),
    (-22.603, 1.05, (1.64769, 33.8)),
    (43.603, 4.03, None),
    (INF, 2.26, None),
    (-281.459, 1.68, (1.72916, 54.7)),
    (-41.378, 1.14, None),
    (-17.748, 1, (1.85478, 24.8)),
    (27.023, 3.3, (1.497, 81.5)),
    (-78.691, 0.15, None),
    (63.292, 4.74, (1.91082, 35.3)),
    (-25.839, 0.15, None),
    (-44.636, 2.1, (1.5311, 55.9)),
    (-44.385, 2, None),
    (-91.245, 1.94, (1.6779, 55.3)),
    (-46.955, 10.3, None),
    (-23.866, 1.57, (1.51742, 52.4)),
    (-45.889, 10.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11714260B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i == 17:
        extra = {
            "surface_type": "even_asphere",
            "conic": 0.0,
            "coefficients": [0.0, *ASPHERE_17],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 8,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", FOCAL / F_NUMBER)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
