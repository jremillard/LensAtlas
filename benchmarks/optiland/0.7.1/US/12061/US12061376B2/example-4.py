"""US12061376B2/example-4: twelve-element fast camera lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
HALF_FIELD = 24.0651
EPD = 51 / 1.47

ROWS = [  # radius, thickness, glass, K, A4 to A10
    (73.4737, 8.4631, (1.94595, 18)),
    (358.7117, 0.2, None),
    (197.7756, 1.5, (1.48749, 70.4)),
    (26.3321, 25.4184, None),
    (-27.8556, 3.9866, (1.80998, 40.9), 0, 2.11365e-05, -1.07669e-08, -1.28093e-11, 2.06627e-14),
    (-45.2786, 0.2, None, 0, 2.14007e-05, -8.32835e-09, -1.37409e-11, 1.42535e-14),
    (142.5003, 1.5, (1.8061, 33.3)),
    (46.1149, 13.897, (1.497, 81.6)),
    (-51.1811, 0.2, None),
    (106.3792, 11.6861, (1.8042, 46.5)),
    (-61.1209, 0.2, None),
    (459.0307, 8.0301, (1.8042, 46.5)),
    (-58.377, 1, (1.72825, 28.3)),
    (35.7948, 1.4413, None),
    (44.5054, 9.606, (1.72916, 54.7)),
    (-95.3391, 1, None),
    (INF, 1.5, None),
    (59.4343, 2.0771, (1.68948, 31), 0, -6.10967e-06, 1.04431e-08, -2.68757e-11, 2.51332e-14),
    (22.2511, 18.9488, None, 0, -6.72047e-06, 3.20264e-09, -2.3314e-11, -6.19077e-14),
    (1728.2052, 5.1523, (1.94595, 18)),
    (-47.9003, 9.3432, None),
    (-33.7163, 2, (1.80998, 40.9), 0, 1.72156e-05, 4.25337e-09, -7.2122e-12, 4.76474e-15),
    (-81.7996, 15.24, None, 0, 8.65688e-06, -3.14887e-09, 0, 0),
    (INF, 1.41, (1.5168, 64.2)),
    (INF, 0.998296, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12061376B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    extra = {}
    if shape:
        conic, *terms = shape
        extra = {"surface_type": "even_asphere", "conic": conic,
                 "coefficients": [0.0, *terms]}  # starts with r^2
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 17,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air", **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(lens.paraxial.f2()),
    "bf": -value(y[-2]) / value(u[-2]),
    "ih": abs(value(lens.trace_generic(0, 1, 0, 0, D).y)),
}
print(json.dumps(out))
