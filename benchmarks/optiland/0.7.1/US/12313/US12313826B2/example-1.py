"""US12313826B2/example-1: 13-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.3402, 1.8, (1.84042, 43.34)),
    (25.8235, 4, None),
    (37.4875, 6.9, (1.6516, 58.54)),
    (363.4633, 0.1, None),
    (22.642, 1.3, (1.79668, 45.37)),
    (12.3983, 3.9, None),
    (31.6092, 1.15, (1.62731, 59.3)),
    (13.9537, 2.5, None),
    (45.7185, 1, (1.62041, 60.12)),
    (9.1338, 3, (1.59507, 35.51)),
    (15.1245, 1, None),
    (23.5684, 12.3, (1.69911, 27.83)),
    (-23.3878, 0.7, None),
    (INF, 1.85, None),  # stop
    (-38.6792, 4, (1.62588, 35.7)),
    (-13.6132, 1.2, (1.86074, 23.01)),
    (72.7558, 1, None),
    (78.2777, 3.4, (1.66755, 41.96)),
    (-15.394, 3.681, None),
    (-33.1936, 2, (1.5168, 64.12)),
    (-30.0403, 1.2, None),
    (-26.8195, 5, (1.59319, 67.87)),
    (-13.5397, 1.8, (1.86074, 23.01)),
    (-16.6014, 37.76869, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    21: (0.0, 5.091e-05, 1.258e-07, -9.225e-10, 5.533e-12),
}


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12313826B2/example-1")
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
lens.set_aperture("EPD", 18.427 / 2.92)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=50.3925)
lens.wavelengths.add(D, is_primary=True)
lens.ray_tracer.set_aiming("robust")

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
out["ih"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
