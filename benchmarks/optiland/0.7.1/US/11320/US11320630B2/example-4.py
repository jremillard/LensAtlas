"""US11320630B2/example-4: three-element infrared lens at 10 um. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
W = 10.0
HALF_FIELD = 66.0
EPD = 3.948 / 1.0185

ROWS = [  # radius, thickness, index at 10 um, K, A4 to A12
    (20.05, 3, 2.585),
    (8.741, 6.306, None, 0, 1.29912e-04, -4e-06, 1.64946e-07, -2.56654e-09, -6.45713e-24),
    (-19.673, 3.4, 2.585),
    (-18.101, 5.572, None, 0, 1.4586e-04, 1.6e-05, -1e-06, 2.42182e-08, 0),
    (INF, 0.392, None),
    (15.832, 6.08, 2.585, 0, 4.5e-05, 4e-06, 0, 0, 0),
    (-25.806, 5.5, None, 0, 2.84459e-04, 6e-06, -1.57157e-07, 8.96003e-09, 0),
    (INF, 1, 4.0031),
    (INF, 0.85, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11320630B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, index, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],
        }  # starts with r^2
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        is_stop=i == 5,
        material=IdealMaterial(index) if index else "air",
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(W, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2()), "ih": abs(value(lens.trace_generic(0, 1, 0, 0, W).y))}
print(json.dumps(out))
