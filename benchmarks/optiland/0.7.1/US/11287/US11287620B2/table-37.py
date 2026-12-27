"""US11287620B2/table-37: 20-element camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD = 16.2
EPD = 72.1 / 4.4

ASPHERES = {28: (0, 2.088e-06, -1.121e-09)}  # K, A4, A6

ROWS = [  # radius, thickness, glass
    (128.481, 5, (1.48749, 70.2)),
    (-775.463, 0.2, None),
    (110.744, 1.5, (1.68376, 37.6)),
    (56.778, 7.4, (1.497, 81.6)),
    (644.825, 2.95, None),
    (89.5, 1.2, (1.8919, 37.1)),
    (39, 6.5, (1.6968, 55.5)),
    (-368.248, 2, None),
    (-237.67, 1.2, (1.7725, 49.6)),
    (27.086, 2, None),
    (28.096, 2, (1.84666, 23.8)),
    (46.99, 16.46, None),
    (-99.422, 1.2, (1.618, 63.4)),
    (41.496, 3.1, (1.8, 29.9)),
    (483.673, 2.32, None),
    (-46.483, 1.2, (1.6516, 58.5)),
    (-1336.266, 29.047, None),
    (INF, 1, None),
    (69.313, 4.307, (1.734, 51.5)),
    (-98.42, 0.2, None),
    (58.658, 5.891, (1.497, 81.6)),
    (-48.637, 1.2, (2.001, 29.1)),
    (-871.247, 4.818, None),
    (49.679, 4.1, (1.51742, 52.4)),
    (-75.433, 1, (1.90043, 37.4)),
    (93.084, 1.5, None),
    (56.247, 4.5, (1.58313, 59.4)),
    (-68.418, 15.173, None),
    (245.133, 2.3, (1.85478, 24.8)),
    (-40.455, 1, (1.804, 46.5)),
    (31.872, 8.068, None),
    (45.43, 4.63, (1.57099, 50.8)),
    (-45.816, 3.344, None),
    (-25.003, 1.2, (1.883, 40.8)),
    (-97.584, 36.884, None),
    (INF, 1.5, (1.51633, 64.1)),
    (INF, 0.994252, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows):
    lens = Optic("US11287620B2/table-37")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == 18,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=HALF_FIELD)
    lens.wavelengths.add(D, is_primary=True)
    return lens


lens = build(ROWS)
out = {"f": value(lens.paraxial.f2())}
# Cut after surface 35, the last curved one: the paraxial focus is the back focus in air.
y, u = build(ROWS[:35]).paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
lens.ray_tracer.set_aiming("robust")
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
