"""US11314066B2/example-5: 16-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (3049.4158, 2, (1.84666, 23.8)),
    (109.934, 7.861, (1.816, 46.59)),
    (-1409.8119, 0.2, None),
    (101.3915, 6.059, (1.816, 46.59)),
    (503.441, 2, None),
    (239.3378, 1.3, (1.816, 46.59)),
    (22.0458, 9.224, None),
    (-40.1436, 1.3, (1.7725, 49.62)),
    (-121.4951, 0.2, None),
    (-196.1454, 4.421, (1.95, 29.37)),
    (-34.6549, 1.015, None),
    (-29.7495, 1.3, (1.59349, 67)),
    (-185.4662, 35.154, None),
    (INF, 0.2, None),  # stop
    (47.068, 3.025, (1.883, 40.66)),
    (271.9137, 10.13, None),
    (176.7677, 2.592, (1.59319, 67.9)),
    (-179.04, 0.2, None),
    (86.4232, 5.895, (1.59319, 67.9)),
    (-27.4209, 1, (1.95, 29.37)),
    (-41.6214, 4.461, None),
    (-33.9616, 1, (1.72825, 28.38)),
    (151.3178, 0.2, None),
    (84.0645, 3.506, (1.71999, 50.27)),
    (-174.4171, 20.335, None),
    (140.7071, 4.753, (1.54814, 45.78)),
    (-72.5378, 2.986, None),
    (-60.386, 1.3, (1.7495, 35.25)),
    (326.8097, 1.986, None),
    (45, 7.77, (1.64, 60.19)),
    (459.8861, 14.081355, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    6: (0.0, 8.90328e-07, -2.96841e-09, 5.16084e-12, -3.05458e-15),
    27: (0.0, 2.61448e-06, 8.65353e-09, -3.00982e-11, 4.50822e-14),
    28: (0.0, -6.11667e-06, 9.18242e-09, -3.76607e-11, 4.75789e-14),
}


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314066B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {"surface_type": "even_asphere", "conic": conic, "coefficients": [0.0, *terms]}
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 14,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 22.7 / 2.92)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=45.74)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
